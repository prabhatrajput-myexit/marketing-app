import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('enroll_owner', Path(__file__).resolve().parents[1] / 'scripts/enroll-owner.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class FakeAWS:
    def __init__(self, account=module.ACCOUNT, enrolled=False, bad_password=False, first_token=False, token_user=module.USERNAME, existing_challenge=False):
        self.account, self.enrolled, self.bad_password = account, enrolled, bad_password
        self.first_token, self.token_user = first_token, token_user
        self.existing_challenge = existing_challenge
        self.calls = []

    def __call__(self, operation, payload=None, service='cognito-idp'):
        self.calls.append((operation, payload))
        if operation == 'get-caller-identity': return {'Account': self.account}
        if operation == 'get-user-pool-mfa-config': return {'MfaConfiguration': 'ON', 'SoftwareTokenMfaConfiguration': {'Enabled': True}}
        if operation == 'admin-get-user': return {'Enabled': True, 'UserStatus': 'CONFIRMED', 'UserMFASettingList': ['SOFTWARE_TOKEN_MFA'] if self.enrolled else []}
        if operation == 'create-user-pool-client': return {'UserPoolClient': {'ClientId': 'test-client', 'ClientSecret': 'test-client-secret'}}
        if operation == 'admin-initiate-auth':
            if self.bad_password: raise module.EnrollmentError('admin-initiate-auth: NotAuthorizedException')
            if self.existing_challenge: return {'ChallengeName': 'SOFTWARE_TOKEN_MFA', 'Session': 'test-existing-session'}
            if self.first_token: return {'AuthenticationResult': {'AccessToken': 'first-login-token'}}
            return {'ChallengeName': 'MFA_SETUP', 'Session': 'test-auth-session'}
        if operation == 'get-user': return {'Username': self.token_user, 'UserMFASettingList': []}
        if operation == 'associate-software-token': return {'SecretCode': 'JBSWY3DPEHPK3PXP', **({} if self.first_token else {'Session': 'test-setup-session'})}
        if operation == 'verify-software-token':
            if payload['UserCode'] != '123456': raise module.EnrollmentError('verify-software-token: CodeMismatchException')
            return {'Status': 'SUCCESS', **({} if self.first_token else {'Session': 'test-verified-session'})}
        if operation == 'admin-respond-to-auth-challenge':
            if self.existing_challenge:
                if payload['ChallengeResponses']['SOFTWARE_TOKEN_MFA_CODE'] != '123456': raise module.EnrollmentError('admin-respond-to-auth-challenge: CodeMismatchException')
                return {'AuthenticationResult': {'AccessToken': 'existing-mfa-token'}}
            if payload['Session'] != 'test-verified-session': raise AssertionError('Unverified session used')
            return {'AuthenticationResult': {'AccessToken': 'never-retain-or-display-this-token'}}
        if operation == 'admin-set-user-mfa-preference': self.enrolled = True; return {}
        if operation == 'delete-user-pool-client': return {}
        raise AssertionError('Unexpected or excessive permission: ' + operation)


class EnrollmentTests(unittest.TestCase):
    def test_wrong_account_refuses_before_password_or_mutation(self):
        aws = FakeAWS(account='wrong-account')
        with self.assertRaises(module.EnrollmentError):
            module.enroll(aws, ask=lambda _: self.fail('Password must not be requested'), show=lambda _: None)
        self.assertEqual([call[0] for call in aws.calls], ['get-caller-identity'])

    def test_existing_mfa_is_preserved_without_creating_client(self):
        aws = FakeAWS(enrolled=True)
        module.enroll(aws, ask=lambda _: self.fail('Do not reset existing MFA'), show=lambda _: None)
        self.assertFalse(any(call[0].startswith(('create-', 'admin-set-', 'delete-')) for call in aws.calls))

    def test_wrong_password_deletes_client_and_never_grants_access(self):
        aws = FakeAWS(bad_password=True)
        with self.assertRaises(module.EnrollmentError): module.enroll(aws, ask=lambda _: 'wrong', show=lambda _: None)
        self.assertEqual(aws.calls[-1][0], 'delete-user-pool-client')
        self.assertFalse(aws.enrolled)

    def test_incorrect_codes_do_not_enable_mfa_and_client_is_deleted(self):
        aws = FakeAWS(); answers = iter(['test-password', '000000', '000000', '000000'])
        with self.assertRaises(module.EnrollmentError): module.enroll(aws, ask=lambda _: next(answers), show=lambda _: None)
        self.assertFalse(aws.enrolled)
        self.assertEqual(aws.calls[-1][0], 'delete-user-pool-client')

    def test_success_uses_verified_session_and_never_grants_group(self):
        aws = FakeAWS(); answers = iter(['test-password', '123456']); output = []
        module.enroll(aws, ask=lambda _: next(answers), show=output.append)
        self.assertTrue(aws.enrolled)
        self.assertEqual(aws.calls[-1][0], 'delete-user-pool-client')
        self.assertNotIn('admin-add-user-to-group', [call[0] for call in aws.calls])
        self.assertNotIn('test-password', '\n'.join(output))
        self.assertNotIn('never-retain-or-display-this-token', '\n'.join(output))
        client = next(payload for op, payload in aws.calls if op == 'create-user-pool-client')
        self.assertFalse(client['AllowedOAuthFlowsUserPoolClient'])
        self.assertEqual(client['ExplicitAuthFlows'], ['ALLOW_ADMIN_USER_PASSWORD_AUTH'])

    def test_private_request_is_removed_and_raw_aws_errors_are_not_exposed(self):
        response = SimpleNamespace(returncode=1, stdout='', stderr='An error occurred (NotAuthorizedException): Incorrect username or password. test-password private-details')
        requests = []
        def run_private(command, **kwargs):
            path = Path(command[command.index('--cli-input-json') + 1][7:])
            requests.append(path)
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
            self.assertEqual(path.parent.stat().st_mode & 0o777, 0o700)
            self.assertEqual(json.loads(path.read_text())['AuthParameters']['PASSWORD'], 'test-password')
            return response
        with patch.object(module.subprocess, 'run', side_effect=run_private) as run:
            with self.assertRaises(module.EnrollmentError) as caught:
                module.AWS('myexit-marketing')('admin-initiate-auth', {'AuthParameters': {'PASSWORD': 'test-password'}})
        args, kwargs = run.call_args
        self.assertNotIn('test-password', ' '.join(args[0]))
        self.assertTrue(requests)
        self.assertFalse(requests[0].exists())
        self.assertFalse(requests[0].parent.exists())
        self.assertNotIn('private-details', str(caught.exception))
        self.assertNotIn('test-password', str(caught.exception))
        self.assertIn('Cognito username/password was rejected', str(caught.exception))

    def test_first_login_token_can_only_enroll_same_owner(self):
        aws = FakeAWS(first_token=True); answers = iter(['test-password', '123456']); output = []
        module.enroll(aws, ask=lambda _: next(answers), show=output.append)
        self.assertTrue(aws.enrolled)
        operations = [op for op, _ in aws.calls]
        self.assertNotIn('admin-respond-to-auth-challenge', operations)
        self.assertNotIn('admin-add-user-to-group', operations)
        self.assertNotIn('first-login-token', '\n'.join(output))
        verification = next(payload for op, payload in aws.calls if op == 'verify-software-token')
        self.assertEqual(verification['AccessToken'], 'first-login-token')
        self.assertNotIn('Session', verification)
        self.assertEqual(operations[-1], 'delete-user-pool-client')

    def test_first_login_token_for_another_subject_is_rejected(self):
        aws = FakeAWS(first_token=True, token_user='different-user')
        with self.assertRaises(module.EnrollmentError): module.enroll(aws, ask=lambda _: 'test-password', show=lambda _: None)
        self.assertNotIn('associate-software-token', [op for op, _ in aws.calls])
        self.assertEqual(aws.calls[-1][0], 'delete-user-pool-client')

    def test_existing_authenticator_challenge_is_verified_without_replacing_key(self):
        aws = FakeAWS(existing_challenge=True); answers = iter(['test-password', '123456']); output = []
        module.enroll(aws, ask=lambda _: next(answers), show=output.append)
        self.assertTrue(aws.enrolled)
        self.assertNotIn('associate-software-token', [op for op, _ in aws.calls])
        self.assertNotIn('admin-add-user-to-group', [op for op, _ in aws.calls])
        self.assertNotIn('existing-mfa-token', '\n'.join(output))
        self.assertEqual(aws.calls[-1][0], 'delete-user-pool-client')

    def test_wrong_existing_authenticator_code_does_not_change_preference(self):
        aws = FakeAWS(existing_challenge=True); answers = iter(['test-password', '000000', '000000', '000000'])
        with self.assertRaises(module.EnrollmentError): module.enroll(aws, ask=lambda _: next(answers), show=lambda _: None)
        self.assertFalse(aws.enrolled)
        self.assertNotIn('admin-set-user-mfa-preference', [op for op, _ in aws.calls])
        self.assertEqual(aws.calls[-1][0], 'delete-user-pool-client')


if __name__ == '__main__': unittest.main()
