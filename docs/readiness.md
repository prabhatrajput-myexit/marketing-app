# Initial marketing preview readiness

**Current implementation:** the later owner-only, low-cost CMS/DEV authorization and its readiness/evidence are recorded in [wordpress-setup-record.md](wordpress-setup-record.md). The table below is preserved historical preview readiness.

Decision date: December 3, 2026. This record covers the separate marketing repository and private preview, not completion of the AWS publishing platform.

**December 7 revision:** the owner requests a status audit and plan for WordPress + Simply Static → S3/CloudFront. The later DEV-only instruction authorizes the destination; it does not remove WordPress from the requested stack. [Current readiness, verified inventory, open decisions and acceptance IDs](wordpress-simply-static-plan.md) supersede the static-only DEV assumption. Preserve this original preview record as history.

**December 7 cost/automation follow-up:** use Simply Static Free for local export and GitHub Actions for validation/deployment. The paid exporter proposal is superseded. The current plan adds AUD-4 and SSDEV-11, keeps integration feasibility explicitly unverified until the local proof, and separates $0 exporter licensing from AWS hosting charges.

| Field | Record | Source |
| --- | --- | --- |
| Ticket | Supplied request: create the marketing repository, push to prabhatrajput-myexit/marketing-app and deploy a MyExit-themed site | Owner chat, December 3, 2026 |
| Ticket revision | Owner selected “Deploy a private Sites preview” after the AWS discovery-only constraint was identified; original attachment has no revision timestamp | Owner chat and supplied AWS marketing brief |
| Inspected commit | App c204822e5d3a97d5e9bd84b64235f71b07434058; infrastructure c8de39b164684a72e29e327a93df4b6f5674fc26; marketing repository initially empty | git rev-parse HEAD, GitHub repository metadata |
| Who | Business owners exploring valuation and exit planning; owner reviews this design; future content managers operate the approved CMS | Request and brief sections 1, 6, 11 |
| What | P-1 branded static site; P-2 accessible working preview interactions; P-3 automated static checks; P-4 separate GitHub source; P-5 owner-private deployment; P-6 AWS architecture and cost plan. Excludes AWS provisioning, production DNS, paid plugins, analytics, forms, native application changes and a live valuation launch | Owner's preview decision; brief sections 22, 26 |
| When | Build and test now, push after write access is available, deploy this reviewed preview; AWS phases require architecture/cost decisions | Owner request and preview decision |
| Where | Separate sibling marketing-app repository; HTML/CSS/JS in site; private Sites hosting. No application routes, APIs or shared contracts changed | Repository boundary and .openai/hosting.json |
| Why | Give the owner a concrete marketing design to review while retaining the architecture-first AWS boundary | Owner request |
| How | Dependency-free static build, asset/link/security checks, desktop/mobile-browser inspection, Git commit and private deployment. Roll back to a previous saved Sites version; AWS remains unchanged | Implementation plan |

## Findings

| Status | Finding | Evidence / decision | Blocking |
| --- | --- | --- | --- |
| Verified | Existing application theme uses blue #2563eb, white and dark gray | apps/web/src/index.css; apps/mobile/lib/theme.ts at inspected app checkout | No |
| Verified | Application and infrastructure checkouts contain unrelated uncommitted changes | git status --short in both repositories; all preserved | No |
| Verified | Target GitHub repository exists, is public and initially empty; no issue found | GitHub get_repo and search_issues on December 3 | No |
| Verified | Marketing AWS identity works; queried S3 inventory contains only the state bucket; CloudFront, Lightsail and Route 53 return no marketing workloads | Read-only AWS CLI, explicit myexit-marketing profile | No |
| Verified | Owner confirmed marketing dev.myexit.com and myexit.com; app.dev.myexit.com and app.myexit.com remain application hostnames. Preserve the existing DEV zone delegation and add only the marketing apex record | Owner follow-up December 3; public DNS; MyExit wiki/cloud-migration.md | No |
| Conflict | Apex and cms.myexit.com resolve to existing parking IPs; app.myexit.com did not resolve in this audit | dig and curl on December 3 | Yes, for production launch and app CTA |
| Verified | Use truthful informational preview interactions until the application URL and launch are verified | Owner-private preview scope | No |
| Unknown | Approved production copy, analytics/consent, reviewers, CMS identity provider, DNS placement and paid budget | Supplied brief and accessible repository/wiki/tracker inspected | Yes, for AWS implementation |

The supplied application AGENTS.md applies within MyExit. This new sibling repository does not change the web application or either native client. Mobile browser responsiveness is tested as web evidence only, never as Android/iOS native evidence. The full platform brief remains open and is tracked separately in docs/implementation-plan.md.
