# MyExit production launch checklist

## Launch decision for myexit.com · December 21, 2026

**The public www site is live. Apex homepage forwarding is configured.** The owner authorized the guides and website policies with valuation links disabled. The [staged candidate](evidence.md#guides-and-production-staging) uses **Explore the guides**, www metadata and disabled store controls. GoDaddy stays authoritative. [Public delivery checks](evidence.md#public-www-verification) passed following the www CNAME change. See the [forwarding checks](evidence.md#apex-forwarding) for propagation and nested link limitations.

### Sequence for this release

1. Completed certificate validation and verified HTTPS on www with the router closed.
2. The owner authorized continuation with the staged release. Confirm mailbox monitoring and website policies. No new analytics or forms have been added.
3. The [staging and activation runbook](operations.md#production-staging) was used for the production release. Follow the [DNS steps](#dns-decision-before-cutover) for www, then apex forwarding.
4. Check public TLS, redirects, pages, disabled valuation routes, indexing, restricted environments, mail DNS and monitoring after the switch.

L02, L03, app-specific dependencies and valuation QA are deferred until a separate valuation launch. For this release L07 requires no valuation links and HTTP 404 on production app routes. The remaining checklist includes longer-term platform controls. Open items still need evidence.

### Decisions the owner needs to make

1. **Launch scope confirmed.** Guides and policies only. Before enabling valuations, obtain application-owner approval for the full production journey and app privacy notice.
2. **Business identity and audience.** Owner confirmed My Exit, Inc., the United States only and three public email addresses on December 21. Confirm mailbox delivery and monitoring, any public business mailing address and any further audience restrictions. No geographic block is configured. Keep personal addresses and credentials out of Git.
3. **Privacy.** Review the [website privacy policy](https://dev.myexit.com/privacy/), [terms](https://dev.myexit.com/terms/), [cookie policy](https://dev.myexit.com/cookies/), [valuation disclaimer](https://dev.myexit.com/disclaimer/) and [contact page](https://dev.myexit.com/contact/). Identify who handles privacy requests. Confirm any additional providers, retention requirements and whether tracking, forms and advertising stay off. Review the final notice for the launch jurisdictions before setting an effective date.
4. **Operations.** Approve an incremental production budget, who controls DNS, alert recipients, recovery expectations and a launch window. The final decision must identify the exact release and configuration after QA.

### WordPress review before freezing the release

- The private DEV theme uses the supplied color wordmark for the header and the full logo with tagline for the footer. Confirm both home links, the mobile menu and the footer on hosted DEV. The existing square favicon remains. Review a square brand icon and a separate social sharing image before launch.
- All eleven HTML files including the error page must contain zero valuation links. Check the guide actions, planner, disabled store controls and every policy link.
- The new draft removes private preview wording and distinguishes browser-only planning selections from data entered in the app. Confirm every statement against the deployed services. In particular, verify app verification requirements, production cookies, request logs, retention and deletion, recipients, processing locations and any transfers. Verify email handling and retention. Review applicable rights, requests and complaints with the policy owner. See [FTC privacy guidance](https://www.ftc.gov/business-guidance/privacy-security) and [California privacy guidance](https://oag.ca.gov/privacy/ccpa) for review. No determination of state law applicability has been made. The marketing notice does not cover app data processing.
- Check actual logging destinations and retention with the infrastructure owner. [AWS describes CloudFront standard logging](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/AccessLogs.html) as configurable. Inspect final production settings before making a retention promise. Recheck browser requests and storage after any tracking or hosting change.
- Prepare indexable output before review. Verify the ten intended page URLs in the sitemap and canonical tags, the page descriptions and social previews. Keep errors out of the sitemap. Check a missing URL returns HTTP 404. Preserve CMS and DEV access controls and DEV noindex headers.

### DNS decision before cutover

Keep GoDaddy authoritative. The private export matched the existing records on both nameservers. Preserve wildcard, mail, verification, CMS, application and delegated records. The owner controls these changes.

1. Add both [validation CNAMEs](https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html) supplied privately from the production certificate request. Use relative names in [GoDaddy DNS](https://www.godaddy.com/help/add-a-cname-record-19236) and retain the records for renewal. The parked www currently uses the wildcard. A new name below www may interrupt its wildcard answer.
2. Wait for issuance, www certificate attachment, approved activation and successful HTTPS tests against the distribution. Add an explicit www CNAME using the distribution hostname alone. Never point www to the apex or use a CDN IP.
3. After www works publicly, configure [GoDaddy permanent domain forwarding](https://www.godaddy.com/help/forward-my-godaddy-domain-12123) from the apex to `https://www.myexit.com` without masking. Test HTTP and HTTPS, path and query handling, and redirect loops. Keep the original snapshot and TTLs private for rollback.

## December 8 launch baseline (superseded)

The first public release should make **Start my valuation** the primary action and keep **Download on the App Store** and **Get it on Google Play** visible but disabled, with the availability explanation. Store publication is not a blocker for that release. The valuation destination must work in production before its CTA is activated. No store badges, QR codes, device detection or intermediate download page are needed.

## Current position

| Area | Evidence and remaining gap |
| --- | --- |
| Visitor journeys | Implemented and browser-tested on restricted DEV. Store controls are native disabled buttons with no URL or handler. [Delivery evidence](visitor-journeys-delivery.md). |
| DEV publication | The [guides release](evidence.md#guides-and-production-staging) is deployed on restricted DEV. |
| CMS access and editing | Owner MFA gateway is verified. Full normal WordPress dashboard editing and Publish to DEV exercise remains open. [Setup record](wordpress-setup-record.md). |
| Production marketing | Public www verified. Apex homepage redirect verified during propagation. Nested path handling, approval registry and automated promotion remain open. |
| Production valuation | Destination and full hosted funnel remain unverified. Application migration records report unresolved OTP/provider acceptance and QA/production readiness. Application owner must supply current evidence; a working DEV first screen does not close this dependency. |
| Recovery | A SQL-only recovery check passed previously. Full CMS restoration, production rollback and measured recovery objectives remain open. [Operations](operations.md). |
| Search indexing | Public-guides export prepared before freeze. Verify www response headers at activation. DEV remains gated with noindex. |
| Measurement | Marketing analytics is disabled. `/go/app` discards query parameters and suppresses referrer information. Placement attribution and cross-domain funnel tracking are not implemented. |
| Repository controls | At this checklist's inspection, `main` had no branch protection or applicable ruleset. Passing CI is recorded, but enforcement must be configured for production delivery. |

The original checklist reviewed `e676f0b`. See the [staging record](evidence.md#guides-and-production-staging) for the subsequent implementation and outstanding checks.

## Required before public launch

Each unchecked item is open. Assign a named person to each role and attach evidence before checking it off. A missing test result is Blocked, not Passed. Existing AWS acceptance IDs are mapped in the final section.

### Scope and application readiness

- [ ] **L01 — Approve the public release scope and budget.** Owner/product owner. The owner selected www, apex forwarding and guides without valuation links. Confirm disabled store buttons and no analytics. Assign the release approver, application owner, DNS owner and incident contact. Approve an updated marketing production cost plan; existing DEV authorization is not a production purchase or deployment approval. **Done when:** a dated scope, budget and named owners are recorded. **Dependency:** none.
- [ ] **L02 — Verify the production application entry point.** Application lead and QA. Candidate: `https://app.myexit.com/valuation/step/1`; this URL is not yet accepted as supported. Verify authoritative DNS, valid TLS, anonymous fresh-session entry, redirects and mobile step 1. Confirm whether sign-in occurs later and whether the CTA promises the actual experience. Resolve any different supported route with the application owner rather than guessing from DEV. **Done when:** the exact URL and observed behavior have signed-off evidence. **Dependency:** L01 and application production readiness.
- [ ] **L03 — Complete the production valuation journey.** Application lead, QA and product owner. Deliver and test production infrastructure, secrets, migrations, verified email/SMS providers, authentication, consent, persistence and results. Resolve the reported Twilio trial/provider restriction and failed email OTP; obtain any required provider approval separately. Test new and returning users, invalid/expired codes, resend limits, interrupted/resumed sessions, reload/back navigation and recoverable errors. Verify the result, its explanation and any delivery/export actually promised in copy. Keep local test OTPs and mock integrations out of production. **Done when:** the full production funnel passes with approved test data; application release checks include separate Web, Android and iOS evidence for affected behavior/endpoints under the application workflow. Store release remains a separate item. **Dependency:** L01; must pass before L02 receives final approval.
- [ ] **L04 — Approve truthful public copy and policies.** Product owner, WordPress editor and policy owner. Remove private-preview/testing-only notices from homepage, guides, FAQ, footer and privacy content. Replace them with approved public wording while retaining the store availability explanation. Confirm cost, completion time, result type and authentication claims with the application team before adding them; omit unsupported “free,” timing, accuracy or guarantee claims. Align marketing and application privacy/contact information with actual data collection and support. Review the educational planner's role and labels. **Done when:** every public page has approved copy and working support/policy links. **Dependency:** L01–L03.

### Production hosting and environment links

- [ ] **L05 — Build the isolated production marketing target.** Infrastructure engineer. Add reviewed production infrastructure in this marketing repository: private S3, CloudFront/OAC, certificates, HTTPS/security headers, routing and 404 behavior, deployment role, retention and logging. Reuse the existing private CMS; do not create a second authoring database. Keep workload resources in the marketing account and restrict access to the intended resources. **Done when:** reviewed infrastructure plan/apply and positive/negative origin/IAM tests are recorded; public requests use static storage, not WordPress/MySQL. **Dependency:** L01.
- [ ] **L06 — Complete the GoDaddy sequence.** DNS owner and infrastructure engineer. Preserve the private snapshot and execute the [DNS steps](#dns-decision-before-cutover). Record both hostname checks and rollback targets.
- [ ] **L07 — Keep production valuation disabled.** Confirm no valuation actions in any published page and no redirects for any production `/go` route. DEV keeps its existing protected mapping. A later valuation launch requires L02 and L03 first.
- [ ] **L08 — Make the frozen artifact suitable for public indexing.** Marketing engineer and editor. Change source/export handling of robots and noindex before exporting the launch candidate. Keep DEV protected with edge noindex, while the same frozen content can be indexable in production. Verify canonical, sitemap, Open Graph URLs, page titles/descriptions, social image and 404 status. Include published pages intended for indexing; exclude CMS, DEV and runtime redirect routes. **Done when:** actual exported bytes and target response headers match the approved indexing design, with no domain rewrite during promotion. **Dependency:** L04, L05. **Files:** `wordpress/mu-plugins/myexit-publishing.php`, theme metadata and export validation.

### Safe publication and editorial workflow

- [ ] **L09 — Enforce repository and deployment permissions.** Repository administrator. Require the relevant CI checks and the agreed review policy on `main`; restrict production deployment to an approved branch and environment. Use a separate environment-bound OIDC role without static AWS keys. Verify content editors cannot grant production approval through their CMS role. If only one person operates the site, explicitly record that limitation and the approved release review arrangement. **Done when:** an unauthorized branch/editor cannot publish and an authorized approver can approve the intended release. **Dependency:** L01, L05.
- [ ] **L10 — Implement exact-release production promotion.** Release engineer. Add the missing production workflow and approval record. Bind approval to release ID, manifest SHA-256, source revision, successful DEV evidence, target configuration digest, approver and time. Copy the tested immutable artifact; do not export/rebuild or replace URLs during promotion. Re-check approval immediately before activation under concurrency control; a newer DEV release invalidates the previous approval. **Done when:** happy path succeeds and tampered bytes, stale approvals, failed checks, interrupted uploads and competing runs cannot activate an unapproved release. **Dependency:** L07–L09.
- [ ] **L11 — Prove the WordPress editor workflow.** WordPress editor and QA. Through the normal MFA/WordPress dashboard, edit a page, resource, image, menu and SEO description; preview; save a draft; publish to DEV; inspect status and retry a failed export. Verify drafts stay private and edits during export fail safely. Keep the homepage `[myexit_store_buttons]` shortcode exactly once and verify the shared footer output. Identify template-owned header/footer labels in the editor guide; do not promise these are menu-managed without implementation. **Done when:** the owner can carry out the documented workflow without scripts and no unexpected content publishes. **Dependency:** L04; existing CMS/DEV are available for this work.
- [ ] **L12 — Confirm deployable source and reliable publication operations.** Release engineer. Reconcile the live CMS files, committed source, source bundle and selected replacement-host bootstrap bundle. The December 21 policy source bundle exists, but the future bootstrap selection must be verified/updated so a rebuild cannot restore older controls. Define how queued/failed exports are detected and retried; the five-minute GitHub poll is best effort. Provide a tested manual fallback or implement a dependable trigger if the agreed service commitment requires one. **Done when:** an operator can identify the deployed revision, recover a stalled queue and rebuild from the intended source. **Dependency:** L09–L11.

### Security, recovery and operations

- [ ] **L13 — Complete the production security review.** Engineer/security reviewer. Check current WordPress/theme/plugin advisories and supported versions; pinned versions alone are insufficient. Verify MFA, editor capabilities, registration/comment/XML-RPC/file-edit restrictions, private database/origin access, least-privilege IAM, certificate renewal, secret handling and release scanning. Select and test appropriate public abuse controls for the static site and application separately. Keep any new contact/newsletter API out of this release unless separately approved and verified. **Done when:** findings are resolved or explicitly accepted by the owner with scope and follow-up. **Dependency:** L05, L09, L11.
- [ ] **L14 — Prove backups and a full CMS restore.** Operations engineer. Agree backup retention and recovery objectives; the existing 24-hour RPO and four-hour RTO proposals are not measured commitments. Restore database, uploads, theme, plugins, private configuration and access controls into an isolated environment. Verify current source selection and an export from the restored CMS. Test the approved independent/offline backup copy and access recovery process. Never restore over the normal application or authoring database as a test. **Done when:** measured recovery, recovered content and export evidence meet approved targets. **Dependency:** L12–L13.
- [ ] **L15 — Prove rollback and CMS-outage independence.** Release engineer and QA. Rehearse activation of a previous verified release plus its matching environment configuration; retain all referenced immutable assets. For the first public release, prepare a tested maintenance/fallback release because no prior production release exists. Exercise post-activation smoke failure and interrupted deployment. In a controlled window, stop CMS/database and confirm public static pages/assets still work, then restore CMS access. **Done when:** rollback, first-launch fallback and outage evidence pass with an operator/runbook. **Dependency:** L10, L14.
- [ ] **L16 — Enable actionable monitoring and support.** Operations owner. Monitor public availability/TLS, valuation entry and application errors, deployment/export failures, backup freshness, certificate expiry, disk capacity and AWS spend. Set approved log retention and keep valuation inputs/contact details out of marketing logs and alerts. Send test alerts to the agreed recipient and document escalation, rollback ownership and support response. **Done when:** alerts actually arrive and the operator can diagnose a failed publish and restore service. **Dependency:** L03, L05, L12–L15.

### Final release approval

- [ ] **L17 — Run release-specific QA.** QA and editor. Execute the matrix below against the frozen launch artifact and relevant target configuration; record browser/device, steps, observed outcome, artifact/run and any issue. Check actual WordPress-exported pages, not just the original `site/` prototype. **Done when:** all required rows pass; failures or unavailable access remain blockers. **Dependency:** L03–L16; L18 if measurement is included.
- [ ] **L18 — Record the measurement decision.** Product owner and analytics engineer. Default recommendation: launch without adding tracking, as currently implemented, and explicitly record that click/start conversion rates will be unavailable. If launch requires measurement, complete the analytics work below, including policy/consent decisions and QA, before approval. **Done when:** the owner accepts no tracking for this release or the approved implementation passes. **Dependency:** L01, L04.
- [ ] **L19 — Approve and publish the exact production candidate.** Named approver and release engineer. Record independent review and stakeholder acceptance of the exact artifact/configuration pair, then follow the launch sequence below. Approval to merge this PR is not production approval. **Done when:** production activation, DNS/HTTPS smoke tests and monitoring results are recorded, with a clear rollback decision. **Dependency:** L01–L18.

## QA matrix for the launch candidate

Every row starts Pending. Attach evidence and mark Passed, Failed or Blocked; use Not applicable only with a concrete approved reason.

| Check | Required result |
| --- | --- |
| Desktop layout | Header, hero, closing section, footer and understanding-value guide show the reviewed guides and planner actions; no overlap or clipped text at normal and narrow desktop widths. |
| Mobile browsers | iOS Safari and Android Chrome on representative devices show usable navigation and guides, readable labels, no horizontal overflow, sufficient spacing and at least 44 CSS px touch targets. Desktop viewport simulation alone is not physical-device evidence. |
| Keyboard and assistive technology | Logical tab order, visible focus, operable mobile menu/planner, appropriate heading/link names and status announcement. Disabled store controls cannot activate and have an understandable unavailable explanation. |
| Store unavailable state | Both exact labels remain visible in homepage section and footer; neither has an active destination/handler. Mouse, touch, Enter and Space cannot trigger a store visit. No empty placeholder. |
| Environment mapping | DEV `/go/app` reaches DEV step 1; production `/go/app` returns 404 without a Location header. No CMS/editor credential forwarding, cross-environment fallback or query-selected target. |
| Valuation entry | Fresh logged-out session, returning session, reload and browser Back behave as approved; step 1 is usable and authentication expectations match copy. |
| Complete valuation | OTP, validation, navigation, retry, persistence and result delivery pass L03; no fixed development OTP or unintended mock behavior. Native evidence is recorded separately by the application release. |
| Redirect rejection | GET/HEAD behavior correct; unsupported methods, unknown `/go/` paths, wrong host and injected `next`/redirect/query parameters cannot create an unintended redirect. |
| Export and content integrity | All published pages, images, styles, fonts and guide links load; no shortcode leaks, missing assets, drafts, credentials, private hosts or unexpected runtime dependencies. Assets remain tied to the release. |
| Public hosting and privacy | Apex and `www` TLS/redirects work; public traffic reaches static hosting; direct S3 is denied; CMS/DEV stay private; agreed headers and privacy notices are present. |
| SEO | Production is indexable as approved; DEV remains noindexed; robots, sitemap, canonical/social metadata, 404 status and public copy match the frozen release. |
| Performance | Agree a launch performance budget and test key pages on a representative mobile connection; record loading, layout stability and usable navigation. Do not fabricate pass thresholds after testing. |
| Approval and failure paths | Unapproved/stale/tampered releases cannot deploy; content changed after approval requires new review; failed activation preserves or restores the known-good pair. |
| Measurement | With tracking disabled, no new analytics requests/events. If enabled, correct placement/store events and consent behavior, cross-domain attribution and absence of form data are verified. |
| Recovery and alerts | Full restore, rollback/fallback, CMS outage and test notification delivery have recorded successful results. |

## Launch sequence

1. Finish required items, resolve open failures and name the launch operator/approver. Confirm valuations remain disabled.
2. Freeze approved CMS content and source versions; export a production-capable artifact once. Validate it and deploy that same candidate to protected DEV with DEV-only access/indexing configuration.
3. Complete the QA matrix and independent review; record exact release/manifest/configuration digests. Freeze the approved candidate. A new DEV release or configuration change requires renewed review.
4. Recheck backups, the tested first-launch fallback/previous release pair, alert recipients, rollback access and DNS snapshot. Confirm the release window with the owner.
5. Obtain production approval for the exact pair. Promote identical verified bytes using the reviewed production runbook; activate only after complete upload and checks.
6. Execute the reviewed DNS cutover if this is the first public launch. Verify authoritative DNS and external resolvers, valid TLS, apex/`www`, homepage/resources, disabled store controls and absence of valuation links.
7. Run production smoke tests immediately and monitor through DNS/CDN propagation and the agreed observation window. Record the release/run, approver, outcome and support handover. Do not mark go-live complete while required smoke checks fail.

## Rollback procedure

1. Pause further activations when public pages fail, the CTA reaches the wrong environment, a required valuation step fails, unapproved content appears or monitoring shows an agreed launch-stop condition.
2. Activate the previous verified **release and configuration pair**. On the first launch, activate the tested fallback. Do not repair production by editing approved release files in place or re-exporting the newest CMS content.
3. If DNS is the fault, restore the documented previous records with the DNS owner; account for cached records and keep the fallback endpoint available during propagation. Marketing rollback does not automatically roll back application data or migrations; use the application's reviewed recovery procedure for those.
4. Re-run public URL/TLS, assets, access/indexing and disabled-route smoke tests. Confirm CMS/DEV remain protected and monitoring recovers.
5. Record incident, actor, timestamps, failed/restored pairs and evidence. Retain immutable files and backups; fix through a new reviewed candidate before relaunch.

## Can follow the first public release

- [ ] **F01 — Publish and verify the mobile applications.** Mobile release owner. Complete separate Apple and Google release requirements, production backend/configuration, privacy/support metadata and actual device acceptance. Verify each public listing's identity, publisher and package/bundle ID (`com.myexit.app` is the current candidate from discovery), availability in intended regions and exact direct URL. Similar names alone are not proof. A missing/unpublished/unverified listing keeps that store button visible and disabled.
- [ ] **F02 — Enable store buttons only after a separate owner decision.** WordPress/marketing engineer. After F01 and approval, introduce centrally managed, capability-restricted WordPress settings for each store URL and enabled state, with validation, change history and an editor preview. Export actual anchors only for an explicitly enabled, verified listing; otherwise export the existing disabled control. Use the existing button styling and exact labels; link directly to each store. Test one-store-only availability and both unavailable. No badges, QR codes, device detection or download landing page.
- [ ] **F03 — Add approved journey measurement if deferred at launch.** Analytics and application engineers. First inventory existing app tracking and consent behavior. Define `valuation_cta_click` with allowlisted `placement` values (`header`, `hero`, `closing`, `footer`, `resource`) and page path; distinguish `valuation_step1_view` from `valuation_started` on the first meaningful input. Record App Store/Google Play events separately as outbound clicks, never installs. Disabled buttons generate no outbound event. No valuation answers, amounts, contacts, company names, OTPs or free-text fields in events.
- [ ] **F04 — Prove attribution before reporting conversion.** Analytics and application engineers. Current query stripping and `noreferrer` intentionally prevent an assumed attribution handoff. Approve a narrowly scoped, privacy-reviewed attribution mechanism and matching app handling; do not forward arbitrary query parameters or credentials. Confirm event deduplication, consent-denied behavior, DEV exclusion and arrival/start attribution in the actual analytics debugger. Update the environment contract and QA evidence. If attribution is not implemented, report click totals and app starts separately without claiming a linked funnel.
- [ ] **F05 — Improve after observing use.** Product owner. Review resource-page CTA opportunities, campaign landing pages, navigation and content using actual feedback/approved measurement. Add named editor/reviewer access only when more users are needed. Treat additional forms, paid services and integration features as separate scoped work.

## Sources and acceptance mapping

The checklist consolidates the current [visitor-journey evidence](visitor-journeys-delivery.md), [CMS/DEV setup record](wordpress-setup-record.md), [environment and promotion contract](environments-and-promotion.md), [operations runbook](operations.md), [architecture](architecture.md) and [full platform acceptance ledger](implementation-plan.md). Historical plan rows are not proof that an item is still absent or already complete; current evidence wins. Application dependencies also use the locally reviewed MyExit `wiki/cloud-migration.md` and `wiki/implementation-status.md`; their production/provider claims require application-owner reconfirmation at L02/L03.

| Existing acceptance | Checklist coverage |
| --- | --- |
| AWS-01–05 authoring/export | L11–L13 |
| AWS-06–07 restricted DEV and verification | L07–L08, L17 |
| AWS-08–12 approval/promotion/rollback | L09–L10, L15, L19 |
| AWS-13–16 static delivery/isolation/secrets | L05, L13, L15, L17 |
| AWS-17 SEO and analytics | L08, L18; F03–F04 only if explicitly deferred |
| AWS-18 dynamic APIs | Excluded from this release; L13 prevents accidental activation |
| AWS-19–20 recovery/costs | L01, L14–L16 |

For each completed item, append: item ID, named owner, tested revision/release/configuration, date, test/run reference, observed result and approving reviewer. Do not mark the entire launch complete because source was merged or DEV passed.
