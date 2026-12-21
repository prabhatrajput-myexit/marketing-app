# Operations

## Current owner-only WordPress and DEV operations

Read [the setup record](wordpress-setup-record.md) for verified status. CMS uses `https://cms.myexit.com` and DEV uses `https://dev.myexit.com`. See [production staging](#production-staging) for www.

The current primary action opens the guides. The educational planner remains on the homepage. No valuation links should appear. The protected DEV route `/go/app` remains reserved for the fixed DEV destination. See the [environment contract](environments-and-promotion.md).

### U.S. website policy pages

The WordPress editor owns the published pages. The repository keeps the reviewed text for new installations in `wordpress/seed/policies.json`. Run `python3 scripts/seed-wordpress.py` to regenerate the Gutenberg seed after updating the policy source. Confirm the revision date in the generator when changing the policies. Do not use bootstrap to overwrite an existing CMS.

For the December 21 policy migration, back up the existing privacy title, body and search description, and deploy the reviewed source files. Mount `scripts/update-policy-pages.php` read-only as `/opt/myexit/update-policy-pages.php` in the CLI service. Run `wp eval-file /opt/myexit/update-policy-pages.php` first. It accepts the checked previous privacy digest or the exact new copy, and refuses conflicting existing pages. Append `apply` only for a reviewed dry run. Verify zero remaining updates, inspect all five pages, then export separately. If interrupted, check for partial changes and avoid overwriting later edits. The previous six-page migration below predates this one.

### December 21 editorial migration

The website policy is a draft for private review. The [launch checklist](production-launch-checklist.md#decisions-the-owner-needs-to-make) identifies information needed before public use. The published WordPress pages and SEO fields remain editable. Keep the current page paths and the protected DEV route.

For a fresh CMS the generator applies the visitor journey, launch, policy and guides copy. For the earlier migration from December 8 content, back up all affected fields and source files before running `wp eval-file /opt/myexit/update-launch-copy.php`. Review the dry run before appending `apply`. Never rerun an older migration over current text.

The migration preflights all six pages, checks for changes again per page and verifies saved values. A failure after writing starts can leave some pages updated. Pause publishing, inspect the saved pages, then recover only affected fields from backup if needed. WordPress revisions alone may omit SEO metadata. An export requires a separate action.

### Visible disabled mobile store buttons

The owner requested both exact store labels to stay visible and disabled. The homepage closing section uses the Gutenberg Shortcode block `[myexit_store_buttons]`; the footer calls the same theme renderer. Both output native `button disabled` controls, explanatory text and no destination/click handler. `wordpress/theme/assets/store-buttons.css` supplies readable disabled styling and stacked mobile layout. Keep one shortcode instance on the homepage so its `get-app` anchor and accessible status ID remain unique.

There are intentionally no editable store URLs or activation toggle yet: a saved setting must not accidentally enable unverified downloads. A later approved store activation must verify the public listing, add narrowly scoped editor settings and revision tracking, and publish a new reviewed export. Do not remove `disabled` or replace the control with a placeholder `href` to simulate availability.

Existing CMS content was updated with `scripts/update-visitor-journeys.php` and its checked replacements in `wordpress/seed/visitor-journeys.json`. Mount the PHP file read-only into the CLI container at `/opt/myexit/update-visitor-journeys.php`, run `wp eval-file /opt/myexit/update-visitor-journeys.php` for a dry run, and add `apply` only after backup/review. Reapplication is a no-op. A mismatched published page or changed target text stops before any page update. The script does not publish DEV. Seed generation uses the same changes for fresh installations; never reseed or replace the live database to update content.

1. Sign in through Cognito with the sole owner account and TOTP, then use the separate WordPress owner login. Initial enrollment keeps the owner group empty until TOTP is verified; the sole owner was activated December 8. Account recovery is administrator-mediated; do not remove MFA to bypass enrollment.
2. Edit pages, published posts, menus and the MyExit SEO description in WordPress. Saving a draft does not enqueue a release. The seed command preserves existing edited content.
3. Choose **Publish to DEV** and refresh the screen for status. It exports a complete published-content snapshot. If content changes during export, the release fails and should be retried after edits finish.
4. The worker checks every minute, and GitHub Actions polls approximately every five minutes. The WordPress screen shows queued, deployed, failed or superseded, plus the DEV link on success. DEV uses its own owner review credential; never reuse the CMS password.
5. Scheduling is best effort. If a release stays queued, an administrator checks the Actions page and can run **Publish WordPress to DEV → Run workflow → main**. GitHub disables public-repository schedules after 60 days of inactivity; re-enable the workflow when needed. This limitation is unsuitable for a promised production publishing SLA. [GitHub schedule docs](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

Only published static files enter the private artifact bucket. Drafts, database backups, owner emails and credentials never belong in public Git or GitHub artifact uploads. Server access uses `aws sso login --profile myexit-admin` and SSM, not SSH or a public database port. Instance and role names are in the setup record. The instance role can prepare requests/backups but cannot activate DEV or read application data. Actions assumes the `marketing-dev` role only for this repository's protected `main` environment.

### One-time owner authenticator enrollment

An administrator-created Cognito user can finish its first password change and receive a login token before TOTP registration. OAuth2 Proxy does not supply Cognito's TOTP setup UI. Keep the owner group empty until MFA is verified. See [AWS TOTP onboarding limitations](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa-totp.html).

For the sole owner, run `python3 scripts/enroll-owner.py` directly in the owner's local Terminal after AWS SSO login. It verifies the marketing account and required-TOTP policy, requests the owner's permanent Cognito password through hidden input, creates an API-only temporary app client, handles either an MFA_SETUP challenge or a first-login access token (checking that token belongs to the expected owner), displays an authenticator setup key locally, verifies a six-digit code, and removes the temporary client. It never changes the password, creates another user, grants the owner group or modifies the normal CMS client. It preserves already-enrolled MFA. Private mode-600 request files inside mode-700 temporary directories are removed after each CLI call; passwords/codes never appear in process arguments or shared logs. Do not run the interactive command through an agent tool or copy its key into chat. `--check` is read-only and safe for an agent.

An empty UserMFASettingList does not by itself prove no authenticator exists: a SOFTWARE_TOKEN_MFA challenge indicates a registered factor. Verify that existing factor; activate its preference without replacing its secret. The helper supports this challenge and preserves the key.

After the owner completes enrollment, verify `admin-get-user` returns CONFIRMED and SOFTWARE_TOKEN_MFA, compare the account to the configured owner, then grant only `marketing-owner` and read back membership. Start a fresh browser sign-in through the CMS entry point; clear the Cognito session with its allowed logout redirect if an earlier session remains. Never reuse an `/oauth2/callback` URL or link directly to Cognito `/login` without the gateway-generated state/PKCE exchange.

On ordinary errors or Ctrl-C, the helper deletes its temporary client. If the process is forcibly killed or cleanup fails, an administrator should inspect only clients named `myexit-owner-enrollment-*` in the marketing pool and delete the identified abandoned enrollment client; preserve `private-wordpress`. A rejected password does not grant access. The helper reports safe error categories without dumping Cognito responses. This administrator-assisted initial setup is not the future multi-editor self-service onboarding flow.

### Installation and patching

- Local entry point: `bash scripts/cms.sh`; environment lives in ignored `wordpress/.env.local` and must be mode 600. The example contains placeholders only. Never run `docker compose down -v` on an existing CMS.
- First install uses WordPress `core install --skip-email`, Simply Static Free 3.9.3, custom theme `myexit`, then `wp eval-file /opt/myexit/bootstrap.php`. Owner password/email must come from private environment, never command history or public logs. The script seeds only missing content.
- Versions/image digests are pinned in Compose/Dockerfile. Verify WordPress/plugin checksums and export compatibility when changing them. A pinned version is not a completed vulnerability assessment.
- Cloud bootstrap downloads a SHA-256-bound private source bundle and retrieves a SecureString environment. Existing-instance user data is ignored by OpenTofu after creation, avoiding a restart that would not rerun cloud-init. Source changes do not automatically roll out through user data; use a reviewed SSM update/restart and verify the source digest, permissions, health and export again. Updating the bootstrap template alone does not patch a running host.
- EC2 source is under `/opt/myexit-marketing`; publisher state under `/var/lib/myexit-publisher`. `myexit-publisher.timer` runs each minute and `myexit-backup.timer` runs daily at 08:00 UTC. Inspect `systemctl status` and redacted `journalctl` via SSM; do not paste raw config or logs into shared docs.

### Releases and recovery

The request binds a release ID to a SHA-256 manifest. Actions rejects modified manifests/archives, traversal, symlinks, private hostnames, unsupported runtime files, missing metadata and broken local links. Files are uploaded under `releases/<id>/` with conditional writes. Routing changes only after complete validation/upload. Versioned asset URLs let old documents keep their matching assets during propagation. Concurrent workflow executions serialize; newer pending exports supersede older requests.

Post-activation smoke failure attempts to restore the previous function. This automatic path and a manually audited rollback drill still need explicit acceptance evidence before production use. Do not delete old releases to roll back. The CloudFront function's code is intentionally ignored by OpenTofu after creation to preserve runtime release selection: **changing the auth digest in tfvars alone does not rotate live access**. An owner credential rotation must preserve the current release, update/publish the function and update the GitHub environment secret together, then prove old credentials denied and new credentials allowed.

Backups contain a transactional SQL dump, uploads, config, theme and MU-plugin plus private environment. They go to the restricted versioned S3 `backups/` prefix, with 30-day retention. SQL consistency does not guarantee a perfectly synchronized media upload during backup; quiesce editing for a full recovery checkpoint. Daily scheduling is not proof of recovery: record a real isolated restore and measured RPO/RTO before marking acceptance complete. Never use the normal application database as a restore target. Cross-account/offline backup copies and notification delivery are future work.

## Production staging

1. Check for later edits and back up WordPress content, SEO fields and source. For the reviewed December 21 policy baseline use `wp eval-file /opt/myexit/update-launch-copy.php guides-only` with the matching theme and seed files. Review the dry run before appending `apply`. Verify zero remaining changes. Never run an earlier copy migration over newer work.
2. Export once through the hosted CLI with `myexit_start_export(true)`. The default dashboard export stays private. Review the complete public-guides release on restricted DEV and record its ID and manifest SHA-256. Any later DEV publication requires a new review.
3. Use the marketing SSO profile. Run `python3 scripts/stage-production.py RELEASE_ID MANIFEST_SHA256` to check the account, deployed DEV status, live selection, archive, profile and files. Append `--stage` to conditionally write and read back private production objects, then the manifest. This operation cannot change routing.
4. Keep state, plan files and variable files private. In `infra/prod`, check the issued certificate before planning with `attach_domains=true`. With the release unset the www host should return 503. Verify TLS using `curl --connect-to www.myexit.com:443:DISTRIBUTION_DOMAIN:443 https://www.myexit.com/` before public DNS. Use the distribution domain output. Never disable TLS verification.
5. Bind the reviewed `approved_release` fields `id`, `manifest_sha256` and `config_sha256` to the [candidate](evidence.md#guides-and-production-staging). The configuration digest uses the rendered router with that ID, approved domains, disabled app mapping and hashes of site and certificate definitions. Record approver, time and revision separately. Pause publication, recheck the active DEV release and all staged bytes, then create and inspect a fresh plan. Apply only the reviewed plan after approval. Default inputs detach the hostname and close routing, so always preserve current settings on later plans.
6. Use the same HTTPS override to verify content, disabled routes, 404, pinned assets, headers and SEO. Then follow the [GoDaddy steps](production-launch-checklist.md#dns-decision-before-cutover). Recheck the live names independently. For rollback restore the previous verified pair. For first-launch failure, clearing the release while retaining the hostname gives a closed 503 response. This still needs a rehearsal and a tested fallback.

No automated production role, approval registry or promotion workflow exists.

## Original Sites design preview

Edit the source in `site/`. Run `npm run check`, `npm run build`, and inspect changed routes/interactions in a browser. GitHub CI runs static checks, build, release/router tests and PHP syntax. The separate DEV publisher uses a narrowly scoped OIDC role; CI itself has no AWS permissions.

Sites uses the existing identity in `.openai/hosting.json`. Build output is `dist/`. Publish through the Sites source synchronization and saved-version deployment workflow, preserving owner-private access. Never put source credentials in files, Git, shell arguments, CI variables or documentation.

The current private preview is a design deliverable. `robots.txt` and meta/header noindex are defense in depth; Sites owner access is the actual restriction. A saved Sites version is the preview rollback unit. Republish a known-good saved version through the Sites tool. No actual rollback drill has been performed.

Source-controlled `_headers` declares a restrictive static policy. Verify the hosting provider applies it; a configuration file alone is not proof of response headers. AWS will require equivalent CloudFront response policies. The preview's 404 page is designed and the local server returns it with HTTP 404; verify hosted routing separately.

## Future production content-manager guide

Not operational until the CMS/pipeline phases pass acceptance:

1. Sign in to cms.myexit.com through the approved identity service and MFA.
2. Edit a page/post using Gutenberg and preview it. Save draft freely; this must not publish a release.
3. Choose **Publish to DEV**. The CMS shows a release ID, build/test state and restricted DEV link. A failed export keeps the prior DEV release and never affects PROD.
4. Review the release on desktop and mobile. Fix issues in WordPress and publish a new DEV release; earlier approval becomes invalid.
5. An authorized approver selects **Approve and Publish to Production** for the exact tested release. Editors cannot approve through their content role.
6. The page shows promotion, smoke-test result and live release ID. Marketing users never run scripts or use AWS credentials.

## Production approval and activation design

The release record holds ID, immutable artifact location, SHA-256 digest, source revision, environment configuration digest, DEV run ID/results, reviewer identity/time, deployment result and rollback history. An approval must match the latest eligible DEV release and still be valid immediately before activation.

Use GitHub protected environments where the repository plan supports reviewers; verify settings in the actual repository before use. This repository is public, but public source must never contain private drafts, secrets, leads or unapproved sensitive content. WordPress exports live in private release storage. GitHub Actions environment approval is a technical enforcement layer; CMS exposes clear status to nontechnical users.

A new DEV release marks outstanding approval superseded in the independent registry. Serialize activation, recheck authorization and digest, then activate a complete release prefix. Assets carry the release ID in their paths. Do not rebuild after approval. If a deployment or smoke test fails, preserve/restore the last known-good release and record the failure.

## Rollback versus restore

Website rollback selects a previously verified/approved release plus its matching configuration, activates it, refreshes only necessary CloudFront entries, smoke tests normal entry points and logs actor/reason. It does not modify WordPress content or its database.

CMS restoration recovers the database, uploads, plugins/themes, configuration and secrets from independent encrypted backups into an isolated environment. Reconcile versions and verify access controls before reconnecting publishing. Do not overwrite production or the developer database for a recovery test.

Proposed backups: daily consistent MariaDB dump plus uploads/configuration, encrypted restricted S3, 30-day lifecycle, weekly protected independent copy and separate retention for approved releases. Provisioning should confirm versioning, deletion boundaries and restore access. Measure RPO/RTO during a real drill before claiming the targets are met.

## Monitoring design

Record CMS health, backup freshness/restore success, export and DEV/PROD failures, CloudFront errors, WAF rate blocks, optional API errors, storage growth and budget thresholds. Use approved notification destinations only; none were contacted during this task. Set log retention and redact cookies, auth headers and business/contact data.

Keep a readable CMS release history for nontechnical users. Suggested statuses: Draft, Exporting, Testing, Ready for review, Approved, Publishing, Live, Failed, Superseded and Rolled back. Include actionable error summaries and retry options, without exposing raw credentials or infrastructure internals.

## Before AWS launch

Verify the authoritative DNS records and certificates, OAC access, restricted DEV access, separate IAM roles, immutable artifact proof, failure/rollback behavior, real backup recovery, SEO, consent and app links. Confirm `app.dev.myexit.com` and `app.myexit.com` still route as before. Do not equate this preview's deployment with AWS readiness.
