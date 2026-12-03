# Operations

## Current preview

Edit the source in `site/`. Run `npm run check`, `npm run build`, and inspect changed routes/interactions in a browser. GitHub CI runs the same static checks and build. It has read-only contents permission and no AWS credentials or deployment role.

Sites uses the existing identity in `.openai/hosting.json`. Build output is `dist/`. Publish through the Sites source synchronization and saved-version deployment workflow, preserving owner-private access. Never put source credentials in files, Git, shell arguments, CI variables or documentation.

The current private preview is a design deliverable. `robots.txt` and meta/header noindex are defense in depth; Sites owner access is the actual restriction. A saved Sites version is the preview rollback unit. Republish a known-good saved version through the Sites tool. No actual rollback drill has been performed.

Source-controlled `_headers` declares a restrictive static policy. Verify the hosting provider applies it; a configuration file alone is not proof of response headers. AWS will require equivalent CloudFront response policies. The preview's 404 page is designed and the local server returns it with HTTP 404; verify hosted routing separately.

## Proposed content-manager guide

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
