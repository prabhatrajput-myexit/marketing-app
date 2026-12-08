# WordPress + Simply Static → S3/CloudFront: status and DEV plan

**Historical audit and full acceptance plan.** The later owner instruction authorizes the sole-owner low-cost CMS/DEV implementation. See [the current implementation record](wordpress-setup-record.md) for completed work and remaining gates. Tables labeled “at audit” below describe the starting point, not today's deployed inventory.

Audit date: December 7, 2026. Source: owner's request to check progress and plan this stack; earlier instruction: “deploy on dev server for now nothing on prod.” Exact chat timestamps and an attachment revision number are unavailable.

Follow-up decision, December 7: use **Simply Static Free + GitHub Actions**. The owner questioned paid-plugin costs and asked to use Actions. Paid exporter licensing is not a prerequisite. Custom export-to-pipeline integration remains implementation work; no deployment is claimed by this plan revision.

**The marketing platform is not finished.** The GitHub repository, approved visual prototype and private Sites preview are complete. WordPress authoring, Simply Static export, AWS DEV hosting and the publishing/recovery workflows are not operational. The correct next deliverable is an editable WordPress site that publishes a verified static release to restricted `dev.myexit.com`.

## Readiness for this audit and plan

| Field | Record | Source |
| --- | --- | --- |
| Ticket | Supplied status/plan request; no issue or PR exists in the marketing repository | Owner chat; GitHub issue/PR queries December 7 |
| Ticket revision | December 7, 2026: WordPress + Simply Static selected, then refined to Free + GitHub Actions; DEV only remains the delivery boundary | Current request and free/Actions follow-ups; December 3 DEV-only instruction and CMS correction |
| Inspected commit | Marketing `251497076dc7f8eed2a24e2352d8c026c24ec94c`; infrastructure `8521d36c3a51d69035aa209d6860652cc336204d`; application `c204822e5d3a97d5e9bd84b64235f71b07434058` | Local Git; marketing remote main matches |
| Who | Owner reviews status/decisions; future content managers edit in WordPress; authorized reviewers use DEV | Request and original brief §§6, 9, 11 |
| What | AUD-1 verify actual progress; AUD-2 reconcile the stack; AUD-3 write phased DEV delivery and acceptance. Excludes implementation, deployment, purchases, production and application changes in this audit | Current request |
| When | Audit now; implement the phases below after their dependencies are resolved | Current request; brief architecture/cost gate |
| Where | Separate marketing repository and marketing AWS account; existing DEV DNS zone supplies the marketing apex record | Existing architecture; scoped live readback |
| Why | Resolve the gap between a working design preview and an operational CMS/export platform | Owner's WordPress correction |
| How | Inspect source, remote/CI, Sites publication, scoped AWS inventory and DNS; verify official plugin documentation; save this plan. Documentation-only rollback is a Git revert after commit | Evidence below |

## How much is complete

Three foundations are complete: repository/checks, design preview, and discovery/design documentation. Five implementation workstreams remain: editable WordPress theme, private CMS, export/release pipeline, restricted AWS DEV delivery, and operational acceptance/handover. This is a milestone count, not a claim that an equal percentage of engineering effort is complete.

| Area | Actual status | Evidence / remaining work |
| --- | --- | --- |
| Repository and CI | Complete for the prototype | GitHub main matches local HEAD; two successful static-check/build runs; no AWS deployment job |
| Visual design and private preview | Complete for design review | Sites publication succeeded; current custom access includes the owner, no groups/external visitors; homepage, three guides, FAQ, planning interaction, privacy and 404 |
| Architecture/discovery | Documented; implementation decisions remain | Account isolation, domain split, cost model and acceptance ledger exist; this plan resolves exporter choice |
| Editable WordPress theme | Not implemented | No PHP/theme files or WordPress environment; `npm run build` copies hand-authored HTML/CSS/JS |
| Private CMS and database | Not deployed in inspected scope | No EC2 or Lightsail instances in marketing `us-east-1`; no CMS configuration in this repository |
| Simply Static and publishing pipeline | Not implemented | No plugin installation, export job, release manifest/registry or Publish to DEV integration |
| S3/CloudFront DEV | Not deployed | Marketing S3 has only its existing state bucket; no CloudFront distribution or ACM certificate; DEV apex has no A/AAAA record |
| Recovery and operational handover | Not implemented | Runbooks are proposals; no actual backup restoration, release rollback or CMS-outage drill |

**Where work stopped:** local branch `codex/marketing-dev-deployment`, at three uncommitted starter files: `infra/dev/versions.tf`, `variables.tf`, and `viewer-request.js.tftpl`. They declare providers/variables and a draft edge function, but no deployable AWS resources. The branch has not been pushed. `.gitignore` and the historical DEV record also have local changes. No marketing workload plan/apply was run in this work. Preserve these files as drafts; review them before reuse.

The earlier static-only DEV draft incorrectly treated DEV-only scope as a reason to omit the CMS. The owner’s correction resolves that: **WordPress + Simply Static is required for the DEV delivery.** Astro is not part of this plan. The original brief §4 already directs using static WordPress export unless a documented requirement needs a separate framework. Staatic was an earlier comparison candidate and is no longer selected.

## Audit evidence and limits

| Check on December 7 | Observed result |
| --- | --- |
| `git status`, HEAD, remote refs | Main at `2514970`; three draft infra files and local documentation/ignore changes; no remote DEV branch |
| `npm run check` | Passed: 12 files, 57 internal links/assets, 53.5 KiB; metadata, indexing, boundaries and sensitive-pattern checks |
| `npm run build` | Passed; dependency-free copy into `dist/`, not a WordPress export |
| GitHub CI | [Latest main run](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/47205834561) and [deployed-source run](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/47205598003) succeeded on December 3; no subsequent runs |
| Sites metadata/publication | Active [owner-private preview](https://myexit-marketing-preview.yummy-kite-5393.chatgpt.site); saved deployment succeeded December 3; access checked December 7 |
| AWS identity | Marketing and development profiles match the expected accounts after owner refreshed SSO |
| Marketing AWS inventory | S3 contains only the bootstrap state bucket; lock table ACTIVE; no DEV state objects, CloudFront distributions, Route 53 zones, or `us-east-1` ACM/EC2/Lightsail workloads |
| DEV authoritative DNS | Zone apex has NS/SOA only; existing application and API aliases remain present |
| Public DNS | `dev.myexit.com` has no A/AAAA; `cms.myexit.com` and `myexit.com` still resolve to the previously recorded parking addresses; `app.dev.myexit.com` resolves |

AWS findings cover the global services listed and regional services in `us-east-1`, not every AWS service/region. No production account was accessed. No AWS resource or DNS change was made in this audit. Browser flows were not rerun because this change is documentation only; prior browser evidence remains in [evidence.md](evidence.md). No native Android/iOS behavior or testing is claimed. The original application's unrelated working changes were preserved.

## Target for this delivery

```mermaid
flowchart LR
  Editor[Editor with MFA] --> CMS[Private WordPress + MariaDB]
  CMS --> Export[Simply Static: local export]
  Export --> Check[Validate and freeze release]
  Check --> Artifact[Private artifact storage + checksum manifest]
  Artifact --> Deploy[GitHub Actions with AWS OIDC]
  Deploy --> S3[Private DEV S3 bucket]
  Reviewer[Authorized reviewer] --> Auth[DEV access gate]
  Auth --> CDN[CloudFront at dev.myexit.com]
  CDN -->|OAC| S3
  CMS --> Backup[Encrypted DB + uploads backups]
```

Use the existing marketing account and OpenTofu conventions. Recommend a small EC2 host with local MariaDB, encrypted storage, SSM administration and no public database or direct CMS origin. Keep the CMS and reviewer identity-provider choice explicit until its MFA, private crawl and cost behavior are proved. The draft shared Basic credential does not satisfy the final named-user/MFA design by itself.

Convert the approved design into a minimal WordPress block theme and reusable Gutenberg patterns. Pages, posts, media, navigation and SEO must be editable through WordPress. Keep application flows under the existing `app` hostnames; no application or native-client changes belong in this delivery.

Use a regular private S3 origin with CloudFront OAC and public-access blocking. AWS documents that OAC cannot secure an S3 website endpoint. [AWS OAC guidance](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)

The current delivery creates only the CMS and restricted DEV marketing service. Production resources, DNS cutover and a production deploy capability remain a later phase. Publishing DEV must not require production credentials. Reuse the existing DEV zone and add only explicitly reviewed apex/certificate records; preserve application/API records and delegation.

## Exporter and cost decision

Simply Static Free is the selected exporter, with a **$0 plugin license cost**. It supports ZIP and local-directory export. Use it to prove that the theme, images, menus, guides and metadata survive export. A dedicated output directory must stay separate from WordPress application files and live releases. [Plugin capabilities](https://wordpress.org/plugins/simply-static/), [local export documentation](https://docs.simplystatic.com/article/99-deploy-to-local-directory)

The earlier $99/year Pro suggestion was for vendor-provided CLI/direct deployment integrations, not a hosting requirement. Pro is not selected. We will maintain our own export completion adapter and GitHub Actions deployment workflow. The vendor's `wp simply-static` command belongs to Pro and must not be assumed available in Free. Prove the free edition's export start/completion/error interface against the pinned plugin version before committing to the one-click integration; if it is inadequate, report the concrete gap and evaluate a free alternative instead of silently adding a paid dependency. [CLI requirements](https://docs.simplystatic.com/article/51-working-with-wp-cli)

The free approach replaces a recurring exporter fee with integration code that we must test and maintain. Editors should still use the CMS's Publish to DEV action, without AWS/GitHub access or shell commands. Ordinary AWS compute, storage, CDN and backup usage remain hosting expenses; a free plugin does not remove those costs.

### GitHub Actions delivery design

1. WordPress runs the free export on the private CMS host. A small integration must distinguish successful completion from a partial or failed export and freeze a release-specific artifact only after success. Confirm the mechanism in the local proof of concept; do not infer completion from a directory becoming nonempty or a timer expiring.
2. A publisher using the CMS host's restricted AWS role uploads the artifact/manifest to a private incoming S3 prefix. It cannot activate DEV or access production. Only export files are transferred, never a database dump, WordPress configuration or credentials.
3. The completion adapter writes a private S3 queue request. A five-minute scheduled GitHub Actions workflow polls it; manual dispatch is available. No GitHub App or personal token is needed on the CMS, and Actions needs no inbound CMS access. This supersedes the initial App-dispatch proposal for owner-only DEV. Schedules are best effort and disable after 60 days of inactivity in public repositories; reliable event-driven dispatch remains future work.
4. Actions assumes a short-lived AWS role using OIDC, restricted to this repository's trusted deployment branch/environment. Inspect the actual subject-claim format when creating the trust policy. The workflow retrieves the declared release, independently validates the manifest and static files, then copies to an immutable DEV prefix and activates it only after checks pass. [GitHub's AWS OIDC guidance](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws)
5. Actions runs authenticated DEV smoke checks, records the result and active release in private status storage readable by the CMS, and returns the status to the editor UI. Failed deployment checks retain or restore the previous release. Serialize activation and reject stale runs; never execute code supplied inside an export artifact.
6. Use a standard hosted Linux runner. Standard hosted runner execution in a public repository is free under the current policy; larger runners and storage have separate rules. Keep release archives, content-bearing failure reports and credentials out of this public repository's logs/artifacts, using private S3 storage instead. Recheck billing if repository visibility or runner type changes. [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

This adds a DEV deployment workflow beside the existing static-preview CI; it has not been implemented. The first proof can manually trigger the workflow for an already completed export, but that alone does not pass the final no-code CMS publishing requirement. No persistent self-hosted runner on the CMS is needed for this design.

The December 3 [$8.63 static-only DEV draft](dev-delivery.md) excludes CMS and is not a budget for this platform. The older [core cost model](costs-and-plugins.md) includes two distributions and omits the identity-service quote. Recalculate a one-DEV-distribution + CMS quote with storage, backup, logs, access, plugin and traffic assumptions in phase 0. The subsequent owner-only low-cost implementation selected t4g.small/20 GB/Cognito, with an approximate $20–25/month allowance recorded in the current setup record.

## Implementation sequence

Effort below is an engineering planning estimate, not elapsed time or a delivery promise. Approximately **7–12 working days** for a verified DEV service after access/cost decisions, assuming one small site and no dynamic forms or purchased-theme migration. Identity integration and export incompatibilities can increase it. Production is additional work.

| Phase | Work and dependency | Exit condition | Estimate |
| --- | --- | --- | --- |
| 0. Finalize DEV design | Review exact CMS/access architecture, users/roles, free export + Actions boundary, monthly hosting quote and scoped OpenTofu plan. Uses this audit, not the old static-only assumption | Written decisions; provisionable plan with only CMS/DEV resources; necessary hosting cost approval | 0.5 day |
| 1. Prove WordPress/export locally | Reproducible WordPress/MariaDB environment; editable block theme/patterns matching approved design; import pages/guides; configure one SEO solution and Simply Static; pin tested versions | Editor changes title/image/menu/post without code; export has working routes/assets and no PHP/private content | 1.5–2.5 days |
| 2. Deploy private CMS | EC2/storage/SSM, identity/MFA, roles, local database, private exporter crawl, patches/scanning and backups. Requires phase 0 access/budget resolution | Authorized editor signs in; anonymous/direct-origin access denied; database private; first consistent backup restores | 1–2 days |
| 3. Deploy restricted AWS DEV | Private bucket/OAC, CloudFront, ACM, identity gate, headers/noindex, logging/budget alarms; review DNS diff before adding apex records | HTTPS DEV works for reviewer; denied anonymously and via origin bypass; app/API records unchanged | 1–1.5 days |
| 4. Connect Publish to DEV | Free-export completion adapter; WordPress action/status UI; private S3 queue and scheduled/manual Actions dispatch; Actions/OIDC validation and deployment; immutable release/manifest; atomic activation and rollback | Editor publishes through CMS; sees release/test status and link; failed/concurrent jobs cannot corrupt current release | 1.5–2.5 days |
| 5. Acceptance and handover | Content-manager exercise; browser/accessibility/performance checks; draft/export failure/tamper tests; restore/rollback/CMS-outage drills; inventory/runbooks and independent review | All applicable DEV criteria below pass with actual evidence; repository/CI and operations docs reflect deployed system | 1–2 days |

Phase 1 can start without paid cloud resources. Phases 2–3 require the reviewed resource/access design. Phase 4 uses the proven export from phase 1 and both deployed services. Every phase updates evidence; a passing build alone never completes a deployed criterion.

## Release behavior to implement

1. **Save draft:** persists only in WordPress. WordPress post publication updates the private CMS; only explicit **Publish to DEV** creates a website release. Unpublished/draft pages must not enter the export.
2. **Publish to DEV:** verify editor capability and request authenticity; queue one export; snapshot or otherwise serialize the content being exported so concurrent edits cannot produce mixed-version content. Record actor, source/code/plugin versions and timestamps. Show queued/running/failed/succeeded status.
3. **Freeze:** export outside the live directory; check routes, links, media, redirects, sitemap/SEO, private URLs/secrets/PHP, accessibility and expected interaction behavior. Assign a unique export ID and SHA-256 file manifest. A Git SHA alone cannot identify WordPress content revisions.
4. **Store/deploy:** archive the validated artifact; prohibit overwrites of completed releases; upload to a unique S3 release prefix; verify checksums before activation. Keep old release assets available while CloudFront configuration propagates. A failed job leaves the active release intact; failed live smoke tests revert activation.
5. **Review/rollback:** tie tests and reviewer status to the release digest; lock activation to prevent stale jobs winning. Restore a known-good release/configuration without rebuilding; record actor/reason/result. Back up WordPress data separately from static releases.
6. **Future production:** add a separate authorized approval and deployment role only in a later approved phase. Promote the same verified artifact without a new WordPress export. Bind approval to release/digest/config; reject stale or tampered approvals. Plan for production canonicals and edge-controlled DEV noindex so promotion will not rewrite approved content. Production indexing must be proved before launch.

## DEV acceptance ledger

New stable IDs are introduced by this December 7 scope decision. Existing AWS-01…AWS-20 IDs in [implementation-plan.md](implementation-plan.md) remain the full-brief ledger; DEV completion will not close deferred production criteria.

| ID | Requirement and source | Required actual evidence | Status at audit |
| --- | --- | --- | --- |
| SSDEV-01 | Private CMS and least-privilege editing; AWS-01/03, brief §6 | MFA editor login; admin/editor separation; anonymous, direct-origin and database access denied | Blocked: no CMS |
| SSDEV-02 | Editable approved design and static compatibility; AWS-02/03 | Normal UI edits to page/post/image/menu/SEO; exported desktop/mobile-web routes and interactions work | Blocked: prototype is not a theme |
| SSDEV-03 | Drafts never deploy; AWS-04 | Save unpublished page and update draft during export; no draft leak, release or unintended activation | Blocked: no CMS pipeline |
| SSDEV-04 | No-code Publish to DEV; AWS-05 | Editor action creates export ID/manifest, deploys and shows status/link; export failure/retry behaves correctly | Blocked: no integration |
| SSDEV-05 | Restricted DEV and private origin; AWS-06 | Named reviewer allowed; anonymous/unapproved/S3/direct-CDN bypass denied; TLS/headers/noindex checked | Blocked: no DEV service |
| SSDEV-06 | Verification and content boundaries; AWS-07/16/17 | Release-specific route/media/SEO/security/accessibility checks; deliberately invalid artifact fails closed | Blocked: prototype checks cover only preview |
| SSDEV-07 | Immutable activation and DEV rollback; brief §§12–13 | Interrupted upload, checksum tamper and concurrent publish rejected; previous release restored with matching assets | Blocked: no release system |
| SSDEV-08 | Marketing/app isolation and DEV-only scope; AWS-15, owner instruction | Saved plan and IAM negative tests; before/after DNS comparison; no production deploy role/resources | Blocked for implementation; audit made no mutations |
| SSDEV-09 | Static hosting survives CMS outage; DEV counterpart of AWS-13/14 | Stop CMS/database in controlled test; DEV pages/assets still succeed for reviewer | Blocked: no hosted stack |
| SSDEV-10 | Recovery, monitoring and handover; AWS-19/20, brief §§20–23 | Restore DB/uploads/config in isolation; measure RPO/RTO; alarm test; actual costs/licenses and editor runbook | Blocked: proposals only |
| SSDEV-11 | Free exporter + GitHub Actions; owner's December 7 cost/Actions follow-ups | End-to-end export/deploy with no Pro plugin/license; completed/failed export handling proved; actual workflow run and scoped OIDC role verified; software license cost $0 | Blocked: plan selected, integration not built |

For each criterion, record Web evidence through normal content-manager/reviewer entry points. Record Android and iOS native evidence as Not applicable only because this separate marketing delivery changes no native route, app behavior or shared contract; responsive browser checks are Web evidence. If app integration is added, reopen readiness and apply the application's web/Android/iOS workflow before editing it.

## Decisions still needed before dependent implementation

| Classification | Decision / exact open question | Sources checked and impact |
| --- | --- | --- |
| Verified | Stack is WordPress + Simply Static Free + GitHub Actions; DEV marketing is `dev.myexit.com`; production waits | Owner request/correction and free/Actions follow-ups, original brief, existing docs |
| Unknown | Which identity service will protect CMS and DEV with named users/MFA, and who may edit/review/administer? | Existing architecture/readiness/operations and accessible tracker contain no selection; blocks access implementation, not the local theme/export proof |
| Unknown | What monthly CMS+DEV hosting/access budget is approved? | Original brief §§7/22 requires approval; old static-only estimate is incomplete; blocks chargeable CMS expansion. No paid exporter purchase is requested |
| Unknown | Who can authorize the precise `cms.myexit.com` DNS record, and does the selected access service require additional DNS changes? | Public root DNS remains GoDaddy; AWS DEV access verified; CMS record/access-provider dependencies unresolved |
| Unknown | Are proposed daily backups, 30-day retention, RPO 24h and RTO 4h acceptable? | Existing operations proposal; no measured recovery yet; affects storage and restore acceptance |
| Conflict resolved | Static-only DEV draft omitted WordPress; earlier exporter comparison suggested Staatic | Superseded by current request; retain historical draft, implement the selected stack |

These questions do not block completing this audit/plan. Make the architecture and quote concrete before requesting any purchase/provisioning approval; do not ask again for DEV-only deployment authorization already supplied. Production remains explicitly outside this delivery.

## Audit acceptance and knowledge outcome

| ID | Requirement | Result |
| --- | --- | --- |
| AUD-1 | Verify source, preview, cloud/DNS and limits | Passed: evidence above; AWS session refreshed and scoped inventory completed |
| AUD-2 | Resolve requested stack and distinguish prototype from platform | Passed: WordPress + Simply Static selected; static-only assumption marked superseded |
| AUD-3 | Produce ordered DEV plan with acceptance/dependencies | Passed: phases, effort assumptions, remaining decisions and stable DEV criteria recorded |
| AUD-4 | Remove the paid-plugin dependency and plan Actions deployment | Passed: Free capabilities and Actions OIDC/billing verified in official docs; custom bridge limitations and SSDEV-11 added |

For AUD-1 through AUD-4, Web/Android/iOS runtime testing is Not applicable: this audit changes documentation only, no UI, application behavior or shared contract. Existing preview checks were rerun as source verification; no new browser/device pass or independent reviewer approval is claimed. The application's `pnpm test:workflow` and PR-body validator were not run: no application-repository change or PR is being submitted by this audit, and the separate marketing repository has neither command.

Updated knowledge: this plan, README, readiness, architecture, cost/plugin selection, implementation plan, historical DEV record and evidence. They preserve earlier decisions while identifying the current stack and actual implementation boundary. Existing draft infrastructure and unrelated application work remain untouched. This paragraph records the original read-only audit; later implementation publication is recorded separately.
