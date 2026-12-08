#!/usr/bin/env python3
"""One-time, owner-run Cognito TOTP enrollment. Requires Python 3 and AWS CLI.

Run in your own Terminal. Passwords/codes use hidden input, never command arguments.
Mode-600 temporary API request files are removed after each call. The temporary
API-only app client is deleted on exit.
This helper cannot grant the marketing-owner group or change the CMS gateway.
"""
import argparse
import base64
import getpass
import hashlib
import hmac
import json
import os
import re
import secrets
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

ACCOUNT = '881441626827'
POOL = 'us-east-1_QTsZoJ8Iu'
USERNAME = 'prabhat'
REGION = 'us-east-1'


class EnrollmentError(Exception):
    pass


class AWS:
    def __init__(self, profile):
        self.profile = profile

    def __call__(self, operation, payload=None, service='cognito-idp'):
        command = ['aws', '--profile', self.profile, '--region', REGION,
                   '--no-cli-pager', service, operation, '--output', 'json']
        try:
            with tempfile.TemporaryDirectory(prefix='myexit-enroll-') as temporary:
                if payload is not None:
                    request = Path(temporary) / 'request.json'
                    with os.fdopen(os.open(request, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as stream:
                        json.dump(payload, stream)
                    command += ['--cli-input-json', 'file://' + str(request)]
                result = subprocess.run(
                    command, capture_output=True, text=True, timeout=45,
                    env=dict(os.environ, AWS_PAGER='', AWS_CLI_AUTO_PROMPT='off'))
        except (OSError, subprocess.TimeoutExpired):
            raise EnrollmentError(operation + ' could not finish. Check AWS CLI access.') from None
        if result.returncode:
            match = re.search(r'An error occurred \(([A-Za-z0-9]+)\)', result.stderr)
            code = match.group(1) if match else 'AWSAccessError'
            # Raw AWS errors can contain identifiers or request details.
            reasons = {
                'incorrect username or password': 'The Cognito username/password was rejected. Use the password chosen on the CMS Cognito password-change page.',
                'secret hash': 'Cognito rejected the temporary app-client secret hash. Ask Codex to inspect the enrollment client configuration.',
                'password attempts exceeded': 'Cognito temporarily limited password attempts. Wait before trying again.',
                'user is disabled': 'The Cognito owner account is disabled.',
                'auth flow not enabled': 'The temporary app client does not permit this authentication flow.',
            }
            detail = next((message for needle, message in reasons.items() if needle in result.stderr.lower()), '')
            raise EnrollmentError(operation + ': ' + code + ('. ' + detail if detail else '')) from None
        return json.loads(result.stdout or '{}')


def preflight(aws):
    identity = aws('get-caller-identity', service='sts')
    if identity.get('Account') != ACCOUNT:
        raise EnrollmentError('Wrong AWS account; refusing to change identity settings.')
    config = aws('get-user-pool-mfa-config', {'UserPoolId': POOL})
    if config.get('MfaConfiguration') != 'ON' or not config.get('SoftwareTokenMfaConfiguration', {}).get('Enabled'):
        raise EnrollmentError('Required TOTP policy is not active; refusing enrollment.')
    user = aws('admin-get-user', {'UserPoolId': POOL, 'Username': USERNAME})
    if not user.get('Enabled') or user.get('UserStatus') != 'CONFIRMED':
        raise EnrollmentError('The owner must finish the initial password change first.')
    return 'SOFTWARE_TOKEN_MFA' in user.get('UserMFASettingList', [])


def secret_hash(secret, client_id):
    return base64.b64encode(hmac.new(secret.encode(), (USERNAME + client_id).encode(), hashlib.sha256).digest()).decode()


def confirm_preference(aws, show):
    aws('admin-set-user-mfa-preference', {
        'UserPoolId': POOL, 'Username': USERNAME,
        'SoftwareTokenMfaSettings': {'Enabled': True, 'PreferredMfa': True},
    })
    if not preflight(aws):
        raise EnrollmentError('Enrollment could not be confirmed in Cognito.')
    show('\nMFA enrollment verified. Reply "MFA done" in Codex to activate the owner group.')


def enroll(aws, ask=getpass.getpass, show=print):
    if preflight(aws):
        show('Your authenticator is already enrolled. No identity settings changed.')
        return
    password = ask('Your NEW Cognito password (hidden): ')
    if not password:
        raise EnrollmentError('No password entered; nothing changed.')
    client = None
    try:
        client = aws('create-user-pool-client', {
            'UserPoolId': POOL,
            'ClientName': 'myexit-owner-enrollment-' + secrets.token_hex(6),
            'GenerateSecret': True,
            'ExplicitAuthFlows': ['ALLOW_ADMIN_USER_PASSWORD_AUTH'],
            'AllowedOAuthFlowsUserPoolClient': False,
            'PreventUserExistenceErrors': 'ENABLED',
            'AuthSessionValidity': 15,
        })['UserPoolClient']
        client_id = client['ClientId']
        auth_hash = secret_hash(client['ClientSecret'], client_id)
        response = aws('admin-initiate-auth', {
            'UserPoolId': POOL, 'ClientId': client_id,
            'AuthFlow': 'ADMIN_USER_PASSWORD_AUTH',
            'AuthParameters': {'USERNAME': USERNAME, 'PASSWORD': password, 'SECRET_HASH': auth_hash},
        })
        password = None
        if response.get('ChallengeName') == 'SOFTWARE_TOKEN_MFA' and response.get('Session'):
            show('Cognito recognizes an existing authenticator. Use its current MyExit CMS code.')
            for attempt in range(3):
                code = ask('Existing authenticator 6-digit code (hidden): ').strip()
                if not re.fullmatch('[0-9]{6}', code):
                    show('Enter exactly six digits.'); continue
                try:
                    signed_in = aws('admin-respond-to-auth-challenge', {
                        'UserPoolId': POOL, 'ClientId': client_id,
                        'ChallengeName': 'SOFTWARE_TOKEN_MFA', 'Session': response['Session'],
                        'ChallengeResponses': {'USERNAME': USERNAME, 'SECRET_HASH': auth_hash, 'SOFTWARE_TOKEN_MFA_CODE': code},
                    })
                except EnrollmentError as error:
                    if 'CodeMismatchException' not in str(error): raise
                    show('Code did not match. Use a fresh code from the existing authenticator.'); continue
                token = signed_in.get('AuthenticationResult', {}).get('AccessToken')
                if not token or aws('get-user', {'AccessToken': token}).get('Username') != USERNAME:
                    raise EnrollmentError('MFA sign-in did not verify the expected owner.')
                confirm_preference(aws, show)
                return
            raise EnrollmentError('Existing authenticator was not verified; no MFA preference changed.')
        access_token = response.get('AuthenticationResult', {}).get('AccessToken')
        challenge_setup = response.get('ChallengeName') == 'MFA_SETUP' and bool(response.get('Session'))
        if challenge_setup:
            setup = aws('associate-software-token', {'Session': response['Session']})
        elif access_token:
            # Cognito can issue a first-login token before TOTP registration.
            # Authorize only enrollment of this same owner; never a CMS session.
            token_user = aws('get-user', {'AccessToken': access_token})
            if token_user.get('Username') != USERNAME:
                raise EnrollmentError('The authentication token does not belong to the expected owner.')
            if 'SOFTWARE_TOKEN_MFA' in token_user.get('UserMFASettingList', []):
                show('Your authenticator is already enrolled; no MFA was replaced.')
                return
            setup = aws('associate-software-token', {'AccessToken': access_token})
        else:
            known = {'NEW_PASSWORD_REQUIRED', 'SOFTWARE_TOKEN_MFA', 'SELECT_MFA_TYPE', 'SMS_MFA', 'MFA_SETUP'}
            challenge = response.get('ChallengeName')
            label = challenge if challenge in known else 'unrecognized response'
            raise EnrollmentError('Cognito returned ' + label + '; no owner access was granted.')
        key = setup.get('SecretCode', '')
        if not re.fullmatch('[A-Z2-7]+', key) or (challenge_setup and not setup.get('Session')):
            raise EnrollmentError('Cognito did not return a valid authenticator setup key.')
        show('\nIn your authenticator app, add a time-based account manually:')
        show('Account name: MyExit CMS (prabhat)')
        show('Setup key: ' + key)
        show('Type: Time based / TOTP; 6 digits; SHA-1; 30-second interval.\n')
        key = None
        for attempt in range(3):
            code = ask('Current 6-digit authenticator code (hidden): ').strip()
            if not re.fullmatch('[0-9]{6}', code):
                show('Enter exactly six digits.'); continue
            try:
                verification = {'UserCode': code, 'FriendlyDeviceName': 'MyExit owner authenticator'}
                verification.update({'Session': setup['Session']} if challenge_setup else {'AccessToken': access_token})
                verified = aws('verify-software-token', verification)
            except EnrollmentError as error:
                if 'CodeMismatchException' not in str(error):
                    raise
                show('That code did not match. Check the setup key and use a fresh code.'); continue
            if verified.get('Status') == 'SUCCESS' and (not challenge_setup or verified.get('Session')):
                break
            raise EnrollmentError('Cognito did not verify the authenticator.')
        else:
            raise EnrollmentError('Authenticator not verified; rerun the helper when ready.')
        if challenge_setup:
            # Complete only this MFA setup challenge; never retain returned tokens.
            aws('admin-respond-to-auth-challenge', {
                'UserPoolId': POOL, 'ClientId': client_id, 'ChallengeName': 'MFA_SETUP',
                'Session': verified['Session'],
                'ChallengeResponses': {'USERNAME': USERNAME, 'SECRET_HASH': auth_hash},
            })
        confirm_preference(aws, show)
    finally:
        password = None
        if client:
            try:
                aws('delete-user-pool-client', {'UserPoolId': POOL, 'ClientId': client['ClientId']})
                show('Temporary enrollment client removed.')
            except EnrollmentError:
                raise EnrollmentError('Temporary client cleanup needs an administrator: ' + client['ClientId']) from None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile', default='myexit-marketing')
    parser.add_argument('--check', action='store_true', help='Read-only enrollment check; does not request a password')
    args = parser.parse_args()
    aws = AWS(args.profile)
    if args.check:
        print('MFA already enrolled.' if preflight(aws) else 'Password confirmed; authenticator enrollment is required.')
        return
    if not sys.stdin.isatty() or not sys.stdout.isatty():
        raise EnrollmentError('Run this helper directly in your own Terminal, not through Codex or redirected output.')
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    enroll(aws)


if __name__ == '__main__':
    try:
        main()
    except EnrollmentError as error:
        sys.exit(str(error))
    except (KeyboardInterrupt, EOFError):
        sys.exit('Enrollment stopped. No owner access was granted.')
