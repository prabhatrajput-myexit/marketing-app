# WordPress and DEV implementation record

Started December 7, 2026 (verification continued into December 8 UTC). WordPress is installed on AWS and its exported DEV site is deployed. The owner MFA gateway is now verified; broader authoring/recovery acceptance remains open. This is not full-platform completion. Update this record as evidence is collected; do not infer completion from configuration files.

December 8 visitor-journey follow-up: the owner authorized implementation with visible disabled store buttons. [Current delivery evidence](visitor-journeys-delivery.md) records the direct step-1 CTA, checked CMS updates, disabled controls, successful DEV release and remaining production/native limits. Historical Open app/homepage routing evidence below describes the earlier release.

December 21, 2026. [Content and website privacy review](evidence.md#wordpress-launch-copy-and-privacy-review) supersedes the earlier DEV release. The [branding rollout and verification](evidence.md#hosted-branding-rollout) records the official logo assets, earlier private DEV release, CMS status readback and remaining bootstrap work. The [production launch plan](production-launch-checklist.md) remains pending.

December 21 follow-up. The [U.S. policies and contact release](evidence.md#us-policy-and-contact-pages) was followed by [guides and production staging](evidence.md#guides-and-production-staging). The latter is the active restricted DEV release. The owner authorized a guides-only launch on www with GoDaddy forwarding the apex. [Production activation](evidence.md#production-activation-before-dns-cutover) verified the certificate and CloudFront delivery before public DNS cutover. [Public www verification](evidence.md#public-www-verification) followed the owner’s CNAME change. Policy review and mailbox delivery still need confirmation.

The [December 21 favicon release](evidence.md#favicon-production-release) supersedes the initial guides release on DEV and production. The owner approved the X and arrow preview. The header, footer and page content are unchanged.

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
| CMS | `i-0409e726353c20900`, t4g.small, 20 GB encrypted gp3; SSM Online; WordPress/MariaDB/gateway running; publisher and backup timers active |
| CMS DNS target | Owner added A `cms` → `54.160.51.135`; two public resolvers confirm. HTTPS redirects to Cognito; sign-in form HTTP 200. Root/www/app/email unchanged by this task |
| CMS identity | Cognito Lite pool `us-east-1_QTsZoJ8Iu`, admin-only signup, TOTP required; sole owner created with notifications suppressed; owner TOTP is now enabled/preferred and marketing-owner membership verified on December 8 |
| DEV | `dev.myexit.com`, CloudFront `E3K0WAXABXOZ5S` / `d3oyh5gsovnigl.cloudfront.net`; private site bucket `myexit-marketing-dev-site-881441626827` |
| Artifact/backup storage | Private/versioned `myexit-marketing-dev-artifacts-881441626827` |
| First frozen release | `20261208021638-b2653467b92c83f5`; 12 files, 201549 bytes; manifest SHA-256 `4b9a00e93bcb38a5a1429fcfd3250892b75171f51026492688a13ddd230c2eb0` |
| First activation | Trusted local administrator ran the same deployment script and verified the WordPress export over TLS before enabling DNS; Actions/OIDC publishing is now separately verified below |
| Hosted negative checks | Anonymous 401, incorrect credential 401, owner 200, missing page 404, authenticated direct distribution 403, direct S3 object 403; noindex header observed |
| Source checks | `npm run check/build` passed; 9 Python release tests and 4 router tests passed; Python compilation passed; PHP syntax checked in pinned WordPress container |
| Package integrity | WordPress core checksums and Simply Static plugin checksums passed. Docker-specific `wp-config-docker.php` generated-file warning and non-writable CLI cache warning observed; no advisory audit claimed |
| GitHub environment | `marketing-dev` exists with only main branch allowed; owner DEV secret stored as environment secret; OIDC subject includes immutable repository/owner IDs |

### Current acceptance, separate from the starting audit

| Criterion | Actual evidence / remaining gate | Status |
| --- | --- | --- |
| SSDEV-01 | Owner completed fresh Cognito/TOTP sign-in and reached WordPress login; gateway AuthSuccess includes marketing-owner. WordPress dashboard/authoring flow still to be confirmed. | Partial |
| SSDEV-02 | Custom theme, 93 valid Gutenberg blocks and export verified. Hosted desktop/mobile interactions pass. Full page/post/media/menu/SEO editing coverage remains open. | Partial |
| SSDEV-03 | WordPress API test: draft save left publish state unchanged; draft edit during export rejected the release with no handoff. Normal UI draft flow remains open. | Partial |
| SSDEV-04 | Hosted free export → private queue → Actions/OIDC → DEV succeeded; deployed status returned to CMS. Normal owner button flow still awaits WordPress dashboard verification. | Partial |
| SSDEV-05 | Owner credential works; anonymous/wrong credential/direct CDN/S3 denied; TLS/noindex/404 observed. Additional reviewers outside current scope. | Passed for sole-owner access gate |
| SSDEV-06 | Export checks, 13 release/router tests and hosted browser flows pass. Full accessibility/performance review remains open. | Partial |
| SSDEV-07 | Tampered digest/files, unsafe archive and incomplete export tests pass. Audited rollback/concurrent interrupted-upload drill remains open. | Partial |
| SSDEV-08 | Reviewed scoped plans/account guards; app DEV alias unchanged. IAM simulation denied CMS activation/application role/secrets and publisher CMS parameter/application role/secrets access. | Partial |
| SSDEV-09 | DEV served its release during CMS maintenance restart while CMS HTTPS was unavailable. A prolonged CMS/database outage drill remains open. | Partial |
| SSDEV-10 | First backup and isolated SQL restore passed (6 published pages, 1 owner, MyExit theme). Full host/media recovery, alerts and operational RPO/RTO remain open. | Partial |
| SSDEV-11 | Free 3.9.3 hosted export, private handoff and successful Actions/OIDC publishing verified; no Pro license. | Passed for DEV automation |

Web evidence is specific to this independent marketing service. For every SSDEV criterion, Android and iOS are **Not applicable to this implementation** because no native marketing route, application behavior, API or shared contract is changed. This does not claim native parity or testing; any later app integration must follow the application's three-platform gate. No independent reviewer signoff is claimed.

### Durable knowledge updates

README and readiness now point here for current implementation; architecture records owner-only identity and queue decisions; costs distinguish current DEV allowance from the historical full-platform estimate; operations covers content editing, queue delays, backup boundaries and credential rotation; the original audit/acceptance IDs remain preserved. The MyExit application worktree/wiki is unchanged because no application behavior or coverage changed.

### Additional future work

- Replace best-effort scheduled polling with reliable authenticated event triggering if publishing reliability becomes a requirement; GitHub schedules may delay/drop and disable after 60 days without public-repo activity.
- Named reviewer SSO and least-privilege editor roles before adding other people.
- Resolve artifact noindex metadata before exact-byte production promotion.
- Prove explicit audited rollback, failure/concurrency cases, full isolated recovery, backup independence and alert delivery.
- Monitor actual AWS charges and disk/release growth; add approved notification destinations. Local completed exports currently accumulate and need a tested retention policy.

## Hosted implementation results

- Source `3564a4c2b3d1b60393d5705620ed87cc551dd8d5` pushed to main after [branch CI 47973087843](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/47973087843) passed. [Main CI 47973213084](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/47973213084) also passed.
- [Actions publication 47973529999](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/47973529999) assumed the DEV OIDC role and deployed hosted WordPress release `20261208024522-1c200619a78cf17e` (12 files). The CMS worker read success back. Initial run 47973290591 proved authentication/empty-queue behavior and is not counted as a new release.
- Automated Chrome on macOS exercised that hosted release at 1440px and responsive widths 320/390/768: no horizontal overflow; all planner choices, forward/reverse modal focus wrap, Escape, FAQ, mobile menu, guide navigation and Back worked; no page errors. These are web tests, not native-device evidence. Screenshots remain outside Git. A mobile text-space issue found visually was corrected in CMS content and seed generation, then exported again.
- First cold hosted export was rejected because its content revision changed, with no publish request. Retry succeeded. A controlled local draft/edit API test confirmed unchanged publish state on draft save and terminal failure/no handoff if content changes during export. Temporary draft data was removed from the isolated CMS afterward.
- Initial Amazon Linux lacked buildx. Added pinned Buildx 0.39.1 with official SHA-256 and fixed source-directory permissions; SSM repair completed installation. OAuth2 Proxy's default groups scope was incompatible with Cognito; explicitly selected `openid email profile` and verified the real sign-in form. Both fixes are in source and on the host.
- Follow-up CMS plan applied four updates, no creates/deletes: narrow worker status-list/request-read permissions, conditional-write enforcement for requests, updated bootstrap and whitespace-only SecureString formatting. Source update SHA-256 `ca01102bf0ff5ffedbfc6da9f2898c68954175966e04c36b2d4b8df860e3a586` was verified on host. CMS restarted; DEV kept serving.
- First backup `backups/20261208T024303Z/backup.tar.gz`: 73757 bytes, private encrypted/versioned S3. Isolated SQL restore took 4.5 seconds and recovered six published pages, one owner and the MyExit theme. Upload/config archive and source entries were inspected. This is a SQL recovery check, **not** a full server restore or operational RTO. The temporary container had no network or application volume and was removed afterward.
- DNS readback confirmed DEV apex A/AAAA and the unchanged app DEV alias `d397cfxgfk7yd7.cloudfront.net`. Public resolvers resolved DEV while macOS temporarily retained negative DNS cache; pre-propagation tests kept the correct TLS hostname with explicit distribution connection. No production/application DNS changes were made.
- Credentials/enrollment instructions are in a mode-600 private local file outside Git. No password, owner email, TOTP secret or private backup is recorded in public knowledge. No account email/notification was sent.

At the December 7 handoff, TOTP/group activation and normal CMS login were pending. The December 8 record below resolves the gateway access portion. The full WordPress authoring/Publish to DEV UI acceptance remains open until exercised through the dashboard.

- [Actions publication 47974278929](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/47974278929) successfully deployed the final spacing correction as release `20261208025123-ab6c9fc31fa34bf5`. Its private status record includes actor, workflow run, source commit, manifest digest, source revision and previous release.
- Existing-instance user data is now ignored after creation to avoid unnecessary stop/start on source-bundle changes; existing host source updates use verified SSM rollout. New/replacement instances still receive the configured bundle. This does not suppress changes to IAM, network, disk or instance size.

- Final host source bundle `334a9e9e3b5fdf191562fae0a4d345148f5cb147937afb5667079f193b06e6c6` verified and extracted without restarting services. Final CMS OpenTofu plan returned **no changes**. Host disk uses 4.1 GB of 20 GB; both timers remain active. Final release status is deployed. At that checkpoint, owner MFA enrollment remained the access handoff blocker; December 8 findings below supersede that status.


## December 8 owner sign-in investigation

Readiness revision: owner supplied screenshots of OAuth callback HTTP 500 and HTTP 403 at approximately 18:03 America/New_York. Inspected clean marketing HEAD `c1a0df205d838af84c51930c0605418e7dfc796c`. This continues the authorized sole-owner CMS setup; no production, application or additional-user scope. Callback authorization codes/state and owner details are excluded from shared evidence.

| Field | Scope/evidence |
| --- | --- |
| Who / why | Sole owner must finish MFA and reach WordPress through the identity gateway |
| What | Investigate both callback errors; verify enrolled TOTP before activating only the existing marketing-owner membership; retain authentication controls |
| When / where | December 8, 2026; marketing account/Cognito/CMS only |
| How | Inspect live identity/group state and redacted gateway errors; apply the smallest supported fix; read back membership and verify normal owner sign-in. Remove membership to roll back an incorrect grant |

Verified: unauthenticated `https://cms.myexit.com/wp-admin/` returns HTTP 302 to the intended Cognito service over valid TLS, with noindex. Source requires both the configured owner email and `marketing-owner` group. Official pinned OAuth2 Proxy callback code distinguishes authorization rejection (403) from token-exchange/session-enrichment errors (usually 500); screenshots alone do not establish the server-side cause. [Pinned callback implementation](https://github.com/oauth2-proxy/oauth2-proxy/blob/v7.15.6/oauthproxy.go)

Unknown pending AWS access: actual MFA enrollment, current group membership and the server-side error details. The administrator SSO session expired; owner refresh requested. No access control has been relaxed or owner membership granted during this initial check. SSDEV-01 remains open until actual evidence is available.

### Findings after SSO renewal

- AWS readback: owner status CONFIRMED, no UserMFASettingList/preferred MFA, no group membership. Pool configuration still requires MFA and enables software tokens. The password-change step completed; authenticator enrollment did not.
- Redacted gateway diagnostics matched the screenshots: repeated unauthorized callbacks (403), a token exchange rejected with `invalid_grant` (500), and an invalid-length OAuth state. These are authentication/callback errors, not evidence that WordPress crashed. The exact invalid-grant cause (expired, consumed or otherwise invalid code) is not inferred from that message alone.
- The private initial access file contained a direct Cognito login shortcut without gateway-generated state/PKCE. Removed that shortcut and replaced the used temporary-password line with permanent-password guidance. Owner WordPress/DEV credentials remain private and unchanged. All browser sign-ins must start at the CMS entry point.
- AWS documents the administrator-created-user first-login/TOTP edge case and the MFA_SETUP API recovery path. Added `scripts/enroll-owner.py` for the sole owner to enroll locally without sharing their password/key/code with the agent. Six isolated tests cover wrong-account refusal, preservation of existing MFA, cleanup after password/code failures, verified-session completion without granting a group, and request/error confidentiality. Read-only live preflight correctly reported enrollment required.
- First owner-run helper attempt returned NotAuthorizedException before MFA setup. The temporary client was removed; readback showed only the original private-wordpress client. No MFA or group change occurred. Enhanced the helper to report a fixed safe reason for password rejection, secret-hash errors or throttling; requested one retry with the permanent Cognito password. Full enrollment and normal sign-in are not yet claimed.

References: [AWS TOTP setup](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa-totp.html), [AdminInitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminInitiateAuth.html), [VerifySoftwareToken](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_VerifySoftwareToken.html). This adds SSDEV-01a (safe owner enrollment/retry/temporary-client cleanup), subordinate to SSDEV-01; the parent stays open pending actual owner MFA and hosted login.

- Second owner-run attempt passed password authentication but the initial helper refused an unhandled response rather than granting access. Added the documented access-token enrollment path alongside MFA_SETUP: verify the token subject with Cognito GetUser, associate/verify TOTP for that same owner, enable preferred TOTP, then read back MFA. It never uses a first-login token to bypass the CMS group gate. Expanded enrollment tests to eight, including another-subject rejection and no token disclosure/group grant. Requested owner retry; successful enrollment remains to be verified.

### Owner access activated — December 8

The next owner-run authentication returned SOFTWARE_TOKEN_MFA. This is evidence of an existing registered authenticator even though AdminGetUser omitted the MFA preference fields. The initial inference that empty preference fields meant no authenticator was therefore incorrect. Enabled and selected the existing software-token preference with AdminSetUserMFAPreference; this operation does not replace the TOTP secret. Readback returned CONFIRMED, UserMFASettingList=[SOFTWARE_TOKEN_MFA], PreferredMfaSetting=SOFTWARE_TOKEN_MFA. [AWS preference semantics](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminSetUserMFAPreference.html)

Before granting access, verified marketing account ID, enabled/confirmed owner, configured owner-email match and verified email, pool MFA ON/software-token enabled, and user preferred TOTP. Added only this existing owner to marketing-owner and verified membership. No password reset, new user, relaxed MFA, gateway bypass, production or application change. Remaining Cognito clients: private-wordpress only; all attempted enrollment clients were removed.

The helper now also verifies an existing SOFTWARE_TOKEN_MFA challenge without replacing its key, then records the preference. Ten isolated enrollment tests pass; live `--check` now reports MFA already enrolled. Owner was given a Cognito logout link with the allowed CMS redirect to clear the old session and asked to verify a fresh sign-in followed by `/wp-admin/`. Actual browser success is still pending at this checkpoint.

### Successful browser verification

Owner confirmed the WordPress login page after the fresh Cognito sign-in flow. Redacted gateway logs at December 8, approximately 18:20–18:21 America/New_York record AuthSuccess with marketing-owner in the authenticated session. This verifies the reported OAuth callback 403/500 access issue is resolved for the normal sign-in path. Anonymous CMS requests still enter Cognito; no gateway bypass was added.

SSDEV-01a owner setup/access handoff: Passed for MFA preference activation, guarded owner-group grant, temporary-client cleanup and fresh gateway sign-in. The account's existing TOTP secret and password were preserved. The WordPress login is a separate second login; the owner was directed to username prabhat and the private WordPress password. WordPress dashboard operations and Publish to DEV through that dashboard are not claimed by this gateway verification. Production and application resources remain unchanged.

## DEV application links — December 8 request

| Readiness | Record |
| --- | --- |
| Request / revision | Owner chat December 8, 2026 (exact timestamp unavailable): implement `/go/app` for DEV only; document later promotion to PROD/other environments; add a reusable skill and agent URL-impact check |
| Inspected HEAD | `e6e02346f37e36696677cfcb0d754ab363a72cfe`; clean working tree |
| Who / why | Owner reviews marketing and opens the existing DEV app; keep content independent of deployment domains |
| What | URL-01 fixed authenticated DEV redirect; URL-02 accessible header/footer links and valid export; URL-03 promotion/environment knowledge; URL-04 reusable skill and every-task URL-impact rule |
| Exclusions | No production resources, DNS, production routing, application code/accounts, new tracking or native application changes; original Sites reference remains separate |
| When / where | Implement and verify in marketing repository, local isolated CMS and existing marketing AWS CMS/DEV only |
| How | Router/security tests, exporter validation and real local export, PHP checks, browser inspection, DEV deployment/readback; preserve previous router/release and changed host files for rollback |

Verified: DEV router currently has no `/go/app` route; release validator requires local links to resolve to files; CMS has header/footer templates; application DEV HTTPS responds 200. Sources: `infra/dev/viewer-request.js.tftpl`, `scripts/release.py`, `wordpress/theme/`, scoped AWS identity and HTTP checks. Verified: only DEV publisher exists; production remains unimplemented. Decision: exact `/go/app` and `/go/app/` use a non-cacheable 302 after DEV access checks, discard query parameters, and go only to `https://app.dev.myexit.com/`. CMS preview hands off to the protected DEV route. Reserve `/go/` from export crawling and allow only these known anchor routes in release validation. Add header/footer Open app links while preserving the planner. Unknown: browser/export/live acceptance remains pending until recorded below. No blocking requirements conflict identified.

### URL-01…04 acceptance and rollout

Readiness findings above describe the pre-edit state. The following evidence supersedes their pending status. All dates here are December 8 America/New_York; release IDs and cloud timestamps use UTC.

| Criterion / source | Implementation | Actual verification / observed result |
| --- | --- | --- |
| URL-01: DEV-only `/go/app` (owner request) | `infra/dev/viewer-request.js.tftpl`; existing CloudFront function updated without changing its owner credential | **Passed.** Six Node router tests; five AWS CloudFront execution cases; live GET and HEAD return 302 to the fixed DEV app, query injection discarded, anonymous/wrong credentials 401, direct distribution host 403, unknown route 404. POST is rejected by the existing GET/HEAD-only distribution with its 403-to-404 custom response; the standalone router test returns 405. No response redirects POST. |
| URL-02: portable visible application links (owner request and readiness decision) | Header/footer anchors, CMS preview handoff, crawl exclusion and strict virtual-route release validation | **Passed.** 23 Python tests total; PHP syntax; full local Simply Static export and prepare/unpack checks. Browser checks at desktop 1280/900 and mobile 390×844 show accessible Open app links and working menu/keyboard handoff. Live authenticated HTTP inspection verifies two links on each of seven HTML pages and assets pinned to the new release. Direct browser navigation verifies the DEV app landing page renders. Browser redirect chaining stopped at the existing DEV credential gate; authenticated redirect behavior was verified by HTTP. |
| URL-03: document later promotion/other environments (owner request) | `docs/environments-and-promotion.md`, architecture/operations/README links | **Passed for documentation.** Describes one shared CMS, per-environment immutable release selection, explicit origins, release/configuration digest approval, no rebuild/domain rewriting, current noindex blocker, activation checks and rollback. PROD/other-environment implementation stays explicitly planned, not deployed. |
| URL-04: reusable skill and every-task check (owner request) | `.agents/skills/myexit-environment-urls/SKILL.md`, installed user skill, `AGENTS.md` | **Passed.** Both copies pass skill validation and match. Every marketing task must record URL impact or a no-impact reason; affected tasks check environment contracts and verification evidence. No global instruction for unrelated projects or additional deployment permission was introduced. |

- Source implementation `9a2f702146e05fbf7e5a243a7884140e8219ba29`; [branch CI 48192125349](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/48192125349) and [main CI 48192300465](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/48192300465) passed. `npm run check`, build, Python/Node suites, container PHP syntax and diff checks passed.
- The router rollout verified that LIVE and DEVELOPMENT matched the inspected old source, preserved the active release/auth digest, tested the new function before publication, and retained a private copy of the previous code. The temporary AWS test harness initially read the response envelope incorrectly; DEVELOPMENT was restored and all five checks rerun successfully before LIVE publication.
- SSM update `4b436330-d4b3-4e1f-846b-ec259616ede2` checked old and new SHA-256 values for exactly four existing CMS files, backed them up, updated the mounted source, checked PHP syntax and started a new export. No CMS page content, password or database was replaced. Publisher/backup timers remained active. Source bundle `819a2a88b7c86cd93d738ac568b3703d049f46c8aa17933867e996b366355ade` is stored privately and selected for future CMS bootstrap; CMS OpenTofu plan returned **no changes**.
- [Actions publication 48192816277](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/48192816277) deployed `20261209000359-0b82c7e33a1cf76c`, 12 files, manifest SHA-256 `eec20dc3fb417b0d8475a1441f4b7ec66ad492a0fce8f23fdfb8647a158cca29`. Previous release: `20261208025123-ab6c9fc31fa34bf5`. Final LIVE router SHA-256: `ebff5e94d874670d9c95da547b9fd199f6b6019342f5d88195b203ed98098eac`; compared byte-for-byte with the new template plus the deployed release and unchanged credential digest.
- CMS `/wp-admin/` still redirects anonymous visitors to Cognito. DEV owner auth, private origin design and noindex remain. No production/app resource, DNS, user, paid service, analytics or native client was changed. Android and iOS native verification is not applicable to this independent marketing/CMS routing change; responsive web checks are not native tests.

Rollback preparation: previous router in the administrator's ignored `.private/app-route/live-before.js`; four CMS files in `/var/lib/myexit-deploy/go-app-20261208/before.tar.gz`. For a full feature rollback, restore those files and the previous router/release together under the marketing-account guard, revert the corresponding source change and restore the prior bootstrap source selection; then recheck CMS/DEV access. Do not roll back by overwriting the CMS database or immutable release files. A rollback drill was not performed in this task. Broader authoring/recovery/production acceptance remains open.

Knowledge corrected: README/current status, architecture membership status, operations onboarding/credential distinction, this readiness/evidence record and the full acceptance ledger. Historical failed attempts remain documented as diagnostics, not success claims.
