# WordPress and DEV implementation record

Started December 7, 2026. Current status: implementation in progress, not a completed deployment. Update this record as evidence is collected; do not infer completion from configuration files.

## Readiness

| Field | Record | Source |
| --- | --- | --- |
| Ticket | Owner: “start with only me … keep costs as low as possible … start the WordPress setup and dev only, nothing on prod … keep updating the context/knowledge base” | December 7 chat; exact timestamp unavailable |
| Ticket revision | This authorizes implementing the low-cost CMS and DEV setup; Free exporter and GitHub Actions remain selected; no paid plugin or production scope | Current request and preceding decisions |
| Inspected commit | marketing `251497076dc7f8eed2a24e2352d8c026c24ec94c`; infra `8521d36c3a51d69035aa209d6860652cc336204d` | Git readback |
| Who | Owner is the only CMS user and DEV reviewer | Current request |
| What | Implement SSDEV-01…11 from the current plan in independently verifiable increments; preserve approved design; no production resources, DNS, application changes, forms or tracking | Current request and DEV plan |
| When | Start with local CMS/theme/free export; prepare and validate minimal cloud resources before applying; publish DEV only after access checks pass | Delivery sequence |
| Where | Separate marketing repository/account; isolated local Docker Compose project; existing DEV DNS zone only for reviewed marketing records | Architecture and scoped audit |
| Why | Turn the accepted visual prototype into editable WordPress content and a repeatable static DEV release | Owner request |
| How | Pin WordPress/exporter versions, exercise CMS editing and free export, test release/auth failure paths, validate OpenTofu/account guards, deploy restricted DEV, update evidence and future production backlog | Current plan and this record |

## Findings and choices

| Classification | Finding / choice | Source | Impact |
| --- | --- | --- | --- |
| Verified | Existing preview and documentation changes plus three infra starter files are uncommitted; preserve them | git status | Continue on existing codex branch without resetting work |
| Verified | Docker is available; no host PHP runtime | Local commands | Run isolated CMS and PHP checks in containers; do not touch application DB |
| Verified | WordPress current stable is 7.1.5; Simply Static Free 3.9.3 advertises compatibility through 7.1.5 | Official WordPress APIs, December 7 | Pin and test exact versions; metadata is not security clearance |
| Verified | Simply Static Free source exposes run_static_export and local-transfer/cleanup hooks | Downloaded official 3.9.3 distribution | Build and test our adapter without Pro CLI |
| Verified | Owner refreshed AWS SSO; marketing account access works | STS and successful scoped applies | Continue CMS/DEV only |
| Verified | Owner selected the connected GitHub email; profile supplied it | Owner response and connected profile | Stored only in private CMS configuration; sole owner |
| Decision | Start one local WordPress + MariaDB stack and reproduce the approved design in editable blocks | Current authorization | No charge or cloud dependency for first proof |
| Decision | One t4g.small/20 GB host, no ALB/NAT/RDS, Cognito TOTP plus owner-group enrollment gate | Owner low-cost authorization and reviewed plans | Applied; hosted owner login still requires DNS/MFA evidence |

## Selected low-cost DEV design

The owner's December 7 instruction authorizes this implementation. Use one t4g.small ARM host with WordPress and MariaDB, 20 GB encrypted gp3, one attached IPv4 address, SSM administration, and Caddy + OAuth2 Proxy in front of the CMS. No ALB, NAT gateway, RDS, paid exporter or paid theme. Cognito Lite supplies password/TOTP authentication; self-registration is disabled and the marketing-owner group starts empty. Add the sole owner to that group only after MFA enrollment is verified. The email comes from the connected GitHub profile and is kept in private configuration, not this public repository.

EC2 pricing API verified $0.0168/hour ($12.26 at 730 hours). Planning allowance is approximately $20–25/month including disk, IPv4, modest backups/logs and light DEV traffic; this is not a hard cap. Cognito's current Lite free allowance covers one direct user, subject to organization-wide usage. No production resource, role or record is included.

The initial DEV reviewer gate uses one owner-specific high-entropy Basic credential over HTTPS at CloudFront; CMS access additionally requires Cognito MFA. The original brief §9 requires authenticated DEV reviewers, not a separate DEV MFA provider. This avoids a second authentication service while only the owner reviews DEV. Do not reuse this credential as the CMS password. Replace the DEV gate with named reviewer SSO before adding other users.

References: [Cognito pricing](https://aws.amazon.com/cognito/pricing/), [Cognito MFA](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html). The first managed-login token can precede enrollment in some Cognito flows, so the empty-group enrollment gate is deliberate.

## Evidence during implementation

- Local isolated WordPress 7.1.5 + MariaDB 11.4 installed; Simply Static Free 3.9.3 activated. Image manifests pinned. No application database was changed.
- MyExit homepage, navigation, privacy and guides seeded; WordPress editor reports 93 valid homepage blocks and no invalid blocks. Most text, groups and FAQs are native Gutenberg blocks; decorative art/interaction markup uses HTML blocks.
- The free exporter successfully completed a restricted crawl and emitted the terminal-success handoff marker. Failures discovered during validation (runtime robots references, unnecessary theme configuration and speculation-rule script) were corrected at source.
- CMS foundation applied: 26 created; host phase: 2 created and one IAM policy updated; DEV: 16 created, followed by two DEV-apex Alias records. No replacements/deletes. Saved plans reviewed before each apply; account guards enforced marketing resources and the existing DEV DNS zone.

The latest audit in wordpress-simply-static-plan.md records the starting point, not the evolving implementation state. Continue recording actual commands, observed results and artifact references here.

## Future production work — not authorized now

- Separate PROD S3/CloudFront, deployment role and exact-release approval.
- Promote the same tested artifact; no rebuild during promotion; prove stale approval and tamper rejection.
- Production apex DNS/HTTPS and www redirect, preserving existing application/email records.
- Public copy/privacy/SEO/indexing and application CTA verification; analytics/forms only with explicit scope.
- Production rollback, CMS-outage resilience, restore objectives, monitoring and independent release review.

All current work is confined to CMS/DEV. Production requirements remain open in AWS-08…12 and the full brief ledger; a DEV pass must not close them.

## Applied inventory and verification — December 7 continuation

| Item | Observed state |
| --- | --- |
| Marketing account/region | 881441626827 / us-east-1; no production/app runtime changes |
| CMS | `i-0409e726353c20900`, t4g.small, 20 GB encrypted gp3; SSM Online; first-boot setup being verified |
| CMS DNS target | A `cms` → `54.160.51.135`; owner asked to update only this GoDaddy record; root/www/app/email untouched |
| CMS identity | Cognito Lite pool `us-east-1_QTsZoJ8Iu`, admin-only signup, TOTP required; sole owner created with notifications suppressed; owner group remains empty pending MFA proof |
| DEV | `dev.myexit.com`, CloudFront `E3K0WAXABXOZ5S` / `d3oyh5gsovnigl.cloudfront.net`; private site bucket `myexit-marketing-dev-site-881441626827` |
| Artifact/backup storage | Private/versioned `myexit-marketing-dev-artifacts-881441626827` |
| First frozen release | `20261208021638-b2653467b92c83f5`; 12 files, 201549 bytes; manifest SHA-256 `4b9a00e93bcb38a5a1429fcfd3250892b75171f51026492688a13ddd230c2eb0` |
| First activation | Trusted local administrator ran the same deployment script and verified the WordPress export over TLS before enabling DNS; this is not yet an Actions/OIDC run claim |
| Hosted negative checks | Anonymous 401, incorrect credential 401, owner 200, missing page 404, authenticated direct distribution 403, direct S3 object 403; noindex header observed |
| Source checks | `npm run check/build` passed; 9 Python release tests and 4 router tests passed; Python compilation passed; PHP syntax checked in pinned WordPress container |
| Package integrity | WordPress core checksums and Simply Static plugin checksums passed. Docker-specific `wp-config-docker.php` generated-file warning and non-writable CLI cache warning observed; no advisory audit claimed |
| GitHub environment | `marketing-dev` exists with only main branch allowed; owner DEV secret stored as environment secret; OIDC subject includes immutable repository/owner IDs |

### Current acceptance, separate from the starting audit

| Criterion | Actual evidence / remaining gate | Status |
| --- | --- | --- |
| SSDEV-01 | Owner-only Cognito/host configured; normal hosted MFA/login still depends on DNS/enrollment. No additional editor requested. | Blocked on owner handoff |
| SSDEV-02 | Custom theme and 93 valid Gutenberg homepage blocks; local export succeeds. Full page/post/media/menu/SEO editing coverage not yet complete. | Partial |
| SSDEV-03 | Drafts do not trigger the explicit publisher by implementation; real draft/concurrent-edit negative flow still needs evidence. | Partial |
| SSDEV-04 | Local free export → validated private artifact → DEV activation works. Hosted button/queue/status round trip still being verified. | Partial |
| SSDEV-05 | Owner credential works; anonymous/wrong credential/direct CDN/S3 denied; TLS/noindex/404 observed. Additional reviewers outside current scope. | Passed for sole-owner access gate |
| SSDEV-06 | Local-link/private-origin/file checks and 13 security/release/router tests pass. Full accessibility/performance review remains open. | Partial |
| SSDEV-07 | Tampered digest/files, unsafe archive and incomplete export tests pass. Audited rollback/concurrent interrupted-upload drill remains open. | Partial |
| SSDEV-08 | Reviewed CMS/DEV-only plans, account guards and scoped IAM; DEV apex only DNS changes. IAM simulator/negative-access evidence still pending. | Partial |
| SSDEV-09 | Separate static origin deployed; controlled CMS outage drill still pending. | Partial |
| SSDEV-10 | Backup code/timer and runbook exist; first backup, isolated restore, alert tests/RPO/RTO not yet verified. | Partial |
| SSDEV-11 | Free 3.9.3 export and deployment code work; actual GitHub Actions/OIDC publishing run remains required. | Partial |

Web evidence is specific to this independent marketing service. For every SSDEV criterion, Android and iOS are **Not applicable to this implementation** because no native marketing route, application behavior, API or shared contract is changed. This does not claim native parity or testing; any later app integration must follow the application's three-platform gate. No independent reviewer signoff is claimed.

### Durable knowledge updates

README and readiness now point here for current implementation; architecture records owner-only identity and queue decisions; costs distinguish current DEV allowance from the historical full-platform estimate; operations covers content editing, queue delays, backup boundaries and credential rotation; the original audit/acceptance IDs remain preserved. The MyExit application worktree/wiki is unchanged because no application behavior or coverage changed.

### Additional future work

- Replace best-effort scheduled polling with reliable authenticated event triggering if publishing reliability becomes a requirement; GitHub schedules may delay/drop and disable after 60 days without public-repo activity.
- Named reviewer SSO and least-privilege editor roles before adding other people.
- Resolve artifact noindex metadata before exact-byte production promotion.
- Prove explicit audited rollback, failure/concurrency cases, full isolated recovery, backup independence and alert delivery.
- Monitor actual AWS charges and disk/release growth; add approved notification destinations. Local completed exports currently accumulate and need a tested retention policy.
