# Marketing architecture

Updated December 8, 2026. The owner authorized the low-cost sole-owner CMS and DEV implementation. The [implementation record](wordpress-setup-record.md) distinguishes applied resources, tested behavior and open gates. Production portions below remain future design. [Environment URLs and promotion](environments-and-promotion.md) define portable content links, DEV-only `/go/app`, and future release/configuration approval.

## Implemented CMS/DEV topology

One ARM `t4g.small` host runs WordPress 7.1.5, MariaDB 11.4, Simply Static Free 3.9.3, Caddy and OAuth2 Proxy. Only the HTTPS identity gateway is reachable publicly; WordPress binds to loopback and the database has no host port. Cognito Lite requires TOTP and administrator-created users. Owner-group membership is granted only after MFA is verified; the sole owner was activated December 8. Administration uses SSM, with no inbound SSH.

WordPress's Publish to DEV action starts the free local export. A terminal-success marker and unchanged content revision allow the root-owned worker to validate and upload a checksum manifest/archive to private S3. GitHub Actions polls the queue and uses a repository/environment-bound OIDC role to validate again, upload immutable release paths, activate CloudFront routing and smoke-test. A failed post-activation smoke check restores previous routing. Status returns through private S3 to the WordPress screen.

The owner-only DEV gate uses a separate high-entropy Basic credential over HTTPS, with only its SHA-256 digest in the edge function. Anonymous requests, incorrect credentials, direct distribution hostnames and direct S3 requests are denied. DEV headers and exported robots metadata prohibit indexing. CloudFront is independent of CMS availability. Production, promotion/approval and named multi-reviewer SSO are not implemented.

GitHub's scheduled poll avoids a GitHub App credential/subscription for this first owner-only setup. Scheduling is best effort and can be delayed/dropped; public-repository schedules automatically disable after 60 days without activity. Manual workflow dispatch is the fallback. A reliable authenticated event trigger is future work before a production publishing commitment. [GitHub schedule behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows)

## Starting architecture — December 3 audit

- MyExit application: React web, Expo/React Native Android and iOS, FastAPI, PostgreSQL, Redis and workers. Reviewed its source, callers, theme, shared contracts and testing guidance. This marketing project changes none of them.
- Infrastructure: OpenTofu in the separate `myexit-infra` repository, with isolated application DEV/QA/PROD configurations. Reuse OpenTofu conventions; do not introduce CDK alongside it.
- A separate AWS marketing account and SSO profile already exist. On December 3, `sts get-caller-identity --profile myexit-marketing` succeeded. Inventory queries found the existing state bucket, no CloudFront distributions, no Lightsail instances and no Route 53 zones in that account. This is a scoped inventory, not a claim about every AWS service or region.
- The existing state bootstrap provides private encrypted/versioned storage, public-access blocking, locking and EBS encryption. Its implementation was inspected; these controls are not a deployed marketing website.
- GitHub target `prabhatrajput-myexit/marketing-app` was public and empty. No tracker issue was found. The owner authenticated the CLI as the repository owner; push/admin permissions were verified. Existing app and infrastructure worktrees contain unrelated work and were not edited.
- GoDaddy is authoritative for `myexit.com`. `dev.myexit.com` is delegated to an existing Route 53 zone in the application development account. Apex/cms hostnames currently resolve to parking endpoints. The owner confirmed marketing uses `dev.myexit.com` and `myexit.com`, and the application uses `app.dev.myexit.com` and `app.myexit.com`.

## Full future topology

```mermaid
flowchart LR
  Editors[Content managers with MFA] --> Access[Identity-aware CMS access]
  Access --> WP[Private WordPress + local MariaDB]
  WP --> Export[Publish to DEV: static export]
  Export --> Releases[Immutable release + SHA-256 manifest]
  Releases --> Checks[GitHub Actions checks]
  Checks --> Dev[DEV CloudFront + private S3]
  Reviewers[Authorized reviewers] --> DevAuth[Identity-aware DEV access]
  DevAuth --> Dev
  Dev --> Approval[Approval bound to tested release ID]
  Approval --> Promotion[Promote the same verified bytes]
  Promotion --> Prod[PROD CloudFront + private S3]
  Visitors[Public visitors] --> Prod
  Releases --> Backup[Independent backups and release retention]
```

The entire marketing workload belongs in the marketing account. Its IAM roles must not read application secrets or databases or assume application deployment roles. Existing application accounts supply only explicitly reviewed DNS changes, not workload access.

## Hostname and environment design

| Host | Origin / owner | Access and behavior |
| --- | --- | --- |
| cms.myexit.com | Marketing account CMS | Identity-aware proxy, MFA; WordPress binds to private/loopback interface; direct origin blocked; database loopback only |
| dev.myexit.com | Marketing account DEV CloudFront/private S3 | Authenticated reviewers; noindex response header, no production analytics; zone-apex Alias in existing DEV zone |
| myexit.com | Marketing account PROD CloudFront/private S3 | Public; approved release only; production metadata, analytics only after consent design |
| www.myexit.com | Marketing redirect endpoint | HTTPS redirect to apex, preserving path/query; certificate covers both |
| app.dev.myexit.com; app.myexit.com | Existing application owners | No routing, secrets, deployment or API changes |

Keep GoDaddy's existing email/MX/TXT and application records. For the production apex, verify GoDaddy's ALIAS/flattening support before selecting a record mechanism. A normal CNAME at the zone apex is not an assumed option. If unsupported, propose a separately approved authoritative-zone migration with an exact record copy and rollback; never change nameservers implicitly. The DEV apex can use a Route 53 Alias to a cross-account CloudFront distribution. DNS changes should be owner-executed or made by an exceptionally narrow DNS role; marketing runtime has no access to the application account.

No separate staging environment is currently configured. DEV performs preview and release verification. CMS is shared authoring, independent of the static public website. Additional static environments require explicit destinations and authorization under the environment contract; no additional CMS is inherently required.

## CMS hosting recommendation

Prefer one small EC2 instance with WordPress and MariaDB on encrypted EBS for the initial authoring workload. An instance role can write narrowly scoped export/backup prefixes without permanent AWS keys. Use SSM for administration, no inbound SSH, database bound locally, and an authenticated outbound tunnel or approved identity proxy for the CMS. Public IP routing for outbound traffic is not permission to open CMS ingress. Caddy + OAuth2 Proxy + Cognito are selected for the sole-owner DEV phase; successful hosted owner MFA remains an evidence gate.

Evaluate Lightsail as the lower-cost alternative: its small bundled plan is simpler, but role-based artifact upload, private access and recovery need a proof of concept. Do not accept permanently stored broad AWS keys to make it convenient. Separate RDS adds cost and operational components that are unnecessary for a low-traffic authoring service; revisit only when recovery/availability requirements warrant it. WordPress availability does not determine public-site availability.

Use Gutenberg and an export-compatible theme with Simply Static Free. The approved visual reference has been converted into a custom WordPress theme with seeded Gutenberg content; the implementation record tracks actual editing/export coverage. Prove local export and its completion/error interface, then connect our own publisher to GitHub Actions. Use OIDC for Actions-to-AWS deployment and a private artifact handoff so Actions does not require public CMS access. No Pro plugin or Astro frontend is required by the selected architecture. See the [Actions delivery design](wordpress-simply-static-plan.md#github-actions-delivery-design).

## Security and release boundaries

- Separate DEV and PROD buckets, distributions, OAC policies, IAM deployment roles and optional APIs. S3 has account and bucket public access blocks, TLS-only policies and access restricted to its distribution. CloudFront uses OAC, HTTPS, compression and a response-header policy.
- CMS account: administrators are restricted; editors cannot deploy production. Disable registration, comments, XML-RPC and dashboard file editing. Restrict REST endpoints and editor access. Require MFA, patching and vulnerability review before plugin upgrades.
- The export worker reads WordPress via loopback, so it does not weaken the editor authentication boundary. It creates a release with immutable identity and checksum. Reject PHP, dumps, credentials, private hostnames, broken links and unsupported dynamic dependencies.
- GitHub uses OIDC with repository/environment-bound subjects, separate roles and minimal permissions. CMS writes an immutable DEV request to private S3 and cannot activate CloudFront or assume an application/production role. No webhook or GitHub App is configured in the initial DEV setup.
- Maintain a release registry independent of WordPress. An approval references release ID, checksum, tested revision, reviewer and time. A newer DEV release invalidates outstanding approval; test status alone never grants approval. Immediately before activation, re-check release status under concurrency control.
- Upload all files under a unique release prefix; validate before activation. Use versioned asset paths so in-flight documents continue to load their matching assets while a CloudFront activation propagates. Keep the old release throughout propagation. Do not upload into the live prefix incrementally.
- Production promotion retrieves the tested artifact and verifies every checksum. No rebuild, new export or hidden content changes. Rollback activates a previously verified release/configuration pair and records reason/actor/result.
- WordPress content uses portable navigation and absolute production canonical/sitemap/Open Graph metadata. The original Sites reference remains separate. DEV is protected and noindexed at the edge and in the current export. Future public indexing must be resolved before freezing a promotion-ready artifact (ADR-010). Routing and any runtime analytics/API configuration require a separately versioned reviewed digest for future promotion.
- Future contact APIs require independent validation, quotas, bot protection, consent, retention, least privilege and restricted administration. No API is enabled now. CORS is never authentication; public JavaScript contains no secret keys.

## Inventory to provision after approval

| Module | Proposed resources |
| --- | --- |
| CMS | Isolated network/security group, EC2, encrypted EBS, SSM instance role, restricted access connector, backups |
| DEV | Private S3, CloudFront/OAC, ACM, restricted reviewer access, noindex policy |
| PROD | Private S3, CloudFront/OAC, ACM, WAF, security headers, redirect handling |
| Pipeline | OIDC provider/roles, immutable artifacts, release registry, concurrency/approval enforcement |
| Monitoring | Logs with retention, alarms, backup/export/deployment status, budget alerts |
| Dynamic API | Optional; API Gateway/Lambda/DynamoDB/SES only after data-handling approval |

This table describes the full future platform. The current implementation plan includes CMS and DEV only; do not provision the PROD/redirect module or grant a production deployment role in this phase.

Use independent marketing state keys and account-ID guards, separate modules and separate plans. Import/reuse existing bootstrap resources rather than recreating them. Reviewed CMS/DEV plans have been applied; see the implementation record for actual counts, resources and test results.

## Decisions

- ADR-001: Owner-private static preview is an explicitly approved interim deliverable; no new frontend framework. AWS/WordPress remains the intended platform.
- ADR-002: Reuse OpenTofu, with all marketing workloads isolated in the marketing account.
- ADR-003: Marketing apexes and application `app` hostnames coexist; preserve DEV delegation and application records. Source: owner's December 3 clarification.
- ADR-004: No nonworking application links, fabricated valuations, collection forms, invented testimonials or production analytics in the preview.
- December 8 visitor-journey decision: the owner explicitly requests visible disabled store buttons while listings remain unverified. These are non-navigating controls with an availability explanation, not nonworking application links. Primary valuation links use the fixed DEV step-1 route. [Scope and acceptance](visitor-journeys-delivery.md).
- ADR-005: Prefer EC2 IAM-role integration, subject to cost/access approval and recovery proof. The December 7 owner-only implementation selects EC2/Cognito and a free exporter; production approvers and apex DNS remain open.
- ADR-006 (December 7): Owner selected WordPress + Simply Static → S3/CloudFront. Convert the approved design to editable WordPress templates and deliver CMS/export/restricted DEV together. Supersedes the static-only DEV draft and earlier suggestion to evaluate Staatic first. Production remains a later authorized phase. Source and stable DEV criteria: [current plan](wordpress-simply-static-plan.md).
- ADR-007 (December 7 follow-up): Owner questioned the paid license and requested GitHub Actions. Select Simply Static Free, our own completion adapter and GitHub Actions/OIDC deployment; $0 exporter licensing. Supersedes the Pro automation proposal in ADR-005's open exporter decision. Validate the free integration before implementation commitments; no paid substitution without a new explicit decision. Source and acceptance: current plan AUD-4/SSDEV-11.

- ADR-008 (December 7 implementation): sole owner, t4g.small/local MariaDB, Cognito TOTP CMS gate, separate owner DEV Basic credential, no ALB/NAT/RDS/paid plugin. Approximate low-traffic allowance $20–25/month; see costs. The user's request supplies authorization for this scoped implementation.
- ADR-009 (December 7 implementation): private S3 queue + five-minute scheduled Actions poll replaces the proposed GitHub App dispatch for initial DEV. Record scheduler limitations and manual dispatch fallback; revisit reliable triggering before production.
- ADR-010: CMS blocks public indexing at source as well as at DEV edge. The current frozen artifact therefore contains noindex metadata/robots. A future production artifact design must resolve indexing before exact-byte DEV-to-PROD promotion; do not silently rewrite approved bytes during promotion.
- ADR-011 (December 8): Owner requested portable `/go/app` navigation for DEV only. Use a fixed authenticated CloudFront redirect, discard query parameters, exclude runtime routes from crawling, and keep environment origins out of content. Production/other-environment promotion remains future work with release plus configuration digest approval. Require a URL-impact check on every marketing task and maintain the reusable skill. See the environment contract and URL-01…04 evidence.
