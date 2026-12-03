# Marketing architecture

Status: proposal, December 3, 2026. The owner authorized a private Sites preview while the AWS design is prepared. AWS deployment and purchases remain gated by the supplied brief. This document distinguishes discovery from the future design.

## Verified existing architecture

- MyExit application: React web, Expo/React Native Android and iOS, FastAPI, PostgreSQL, Redis and workers. Reviewed its source, callers, theme, shared contracts and testing guidance. This marketing project changes none of them.
- Infrastructure: OpenTofu in the separate `myexit-infra` repository, with isolated application DEV/QA/PROD configurations. Reuse OpenTofu conventions; do not introduce CDK alongside it.
- A separate AWS marketing account and SSO profile already exist. On December 3, `sts get-caller-identity --profile myexit-marketing` succeeded. Inventory queries found the existing state bucket, no CloudFront distributions, no Lightsail instances and no Route 53 zones in that account. This is a scoped inventory, not a claim about every AWS service or region.
- The existing state bootstrap provides private encrypted/versioned storage, public-access blocking, locking and EBS encryption. Its implementation was inspected; these controls are not a deployed marketing website.
- GitHub target `prabhatrajput-myexit/marketing-app` was public and empty. No tracker issue was found. The owner authenticated the CLI as the repository owner; push/admin permissions were verified. Existing app and infrastructure worktrees contain unrelated work and were not edited.
- GoDaddy is authoritative for `myexit.com`. `dev.myexit.com` is delegated to an existing Route 53 zone in the application development account. Apex/cms hostnames currently resolve to parking endpoints. The owner confirmed marketing uses `dev.myexit.com` and `myexit.com`, and the application uses `app.dev.myexit.com` and `app.myexit.com`.

## Proposed topology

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

No separate staging environment. DEV performs preview and release verification. CMS is shared authoring, independent of the static public website.

## CMS hosting recommendation

Prefer one small EC2 instance with WordPress and MariaDB on encrypted EBS for the initial authoring workload. An instance role can write narrowly scoped export/backup prefixes without permanent AWS keys. Use SSM for administration, no inbound SSH, database bound locally, and an authenticated outbound tunnel or approved identity proxy for the CMS. Public IP routing for outbound traffic is not permission to open CMS ingress. The provider and access policy are an open approval decision.

Evaluate Lightsail as the lower-cost alternative: its small bundled plan is simpler, but role-based artifact upload, private access and recovery need a proof of concept. Do not accept permanently stored broad AWS keys to make it convenient. Separate RDS adds cost and operational components that are unnecessary for a low-traffic authoring service; revisit only when recovery/availability requirements warrant it. WordPress availability does not determine public-site availability.

Use Gutenberg and an export-compatible theme. The current hand-authored design is a visual reference to convert into WordPress templates/block patterns in an approved CMS phase, not an installed WordPress theme.

## Security and release boundaries

- Separate DEV and PROD buckets, distributions, OAC policies, IAM deployment roles and optional APIs. S3 has account and bucket public access blocks, TLS-only policies and access restricted to its distribution. CloudFront uses OAC, HTTPS, compression and a response-header policy.
- CMS account: administrators are restricted; editors cannot deploy production. Disable registration, comments, XML-RPC and dashboard file editing. Restrict REST endpoints and editor access. Require MFA, patching and vulnerability review before plugin upgrades.
- The export worker reads WordPress via loopback, so it does not weaken the editor authentication boundary. It creates a release with immutable identity and checksum. Reject PHP, dumps, credentials, private hostnames, broken links and unsupported dynamic dependencies.
- GitHub uses OIDC with repository/environment-bound subjects, separate roles and minimal permissions. CMS can request a build but cannot assume the production role. Webhooks use short validity, authenticated signatures and replay IDs.
- Maintain a release registry independent of WordPress. An approval references release ID, checksum, tested revision, reviewer and time. A newer DEV release invalidates outstanding approval; test status alone never grants approval. Immediately before activation, re-check release status under concurrency control.
- Upload all files under a unique release prefix; validate before activation. Use versioned asset paths so in-flight documents continue to load their matching assets while a CloudFront activation propagates. Keep the old release throughout propagation. Do not upload into the live prefix incrementally.
- Production promotion retrieves the tested artifact and verifies every checksum. No rebuild, new export or hidden content changes. Rollback activates a previously verified release/configuration pair and records reason/actor/result.
- Environment-independent content includes a production canonical origin for the future AWS artifact. DEV is protected and noindexed at the edge. Any runtime analytics/API configuration has a separately versioned reviewed digest. Preview metadata currently uses the private Sites URL; migration changes it once before DEV verification.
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

Use independent marketing state keys and account-ID guards, separate modules and separate plans. Import/reuse existing bootstrap resources rather than recreating them. No plan/apply has been run for marketing workloads.

## Decisions

- ADR-001: Owner-private static preview is an explicitly approved interim deliverable; no new frontend framework. AWS/WordPress remains the intended platform.
- ADR-002: Reuse OpenTofu, with all marketing workloads isolated in the marketing account.
- ADR-003: Marketing apexes and application `app` hostnames coexist; preserve DEV delegation and application records. Source: owner's December 3 clarification.
- ADR-004: No nonworking application links, fabricated valuations, collection forms, invented testimonials or production analytics in the preview.
- ADR-005: Prefer EC2 IAM-role integration, subject to cost/access approval and recovery proof. CMS access provider, paid exporter, approvers and production apex DNS method remain open.
