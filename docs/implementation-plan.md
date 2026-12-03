# Delivery phases and acceptance

The initial owner-approved scope is the private preview, GitHub source and AWS plan. This is **not** completion of the full supplied AWS marketing platform brief. Production custom domains and WordPress have not been deployed. Architecture/cost approval must precede chargeable resources.

## Phases

1. **Discovery and preview (current):** preserve application worktrees, verify branding and AWS/DNS boundaries, build a complete static design, test it, push separate GitHub source and publish owner-private Sites preview. Evidence: `docs/evidence.md`.
2. **Architecture approval:** approve EC2 vs Lightsail, identity/access provider, editor/reviewer roles, plugin choice, costs, backup objectives and exact apex DNS mechanism. Review OpenTofu plans in the marketing account before apply.
3. **Infrastructure:** independently test CMS, DEV, PROD, artifact/registry and monitoring modules. Prove private buckets/OAC, least-privilege IAM and no application access. Do not expose DNS until the corresponding endpoint and access control pass.
4. **CMS:** implement the approved design as editable WordPress block templates; test a maintained exporter, MFA and least-privilege editor. Verify draft saves do not deploy. Test export through private loopback, deleted pages, redirects and theme/plugin incompatibilities.
5. **Publishing:** implement editor-facing Publish to DEV, protected immutable artifact promotion, release-specific approval, concurrent-release invalidation, rollback and status display. Test negative authorization and tampering cases.
6. **Optional API/analytics:** approve actual fields, recipients, consent, retention, rate limits and provider IDs before creating or enabling them. No contacts, newsletter or comments are enabled by default.
7. **Acceptance:** test actual hosted routes, restricted access, SEO, content, accessibility, realistic performance, security boundaries and backup restoration. Record actual device/browser evidence. Never substitute a successful build for an exercised flow.
8. **Handover:** publish actual resource inventory, content-manager guide, approval guide, incident/rollback/restore runbooks and evidence. Obtain independent review before the production launch.

## Full brief acceptance ledger

Stable IDs map to section 24 of the supplied brief. They deliberately remain blocked until implemented and verified.

| ID | Requirement | Current evidence/status | Required proof |
| --- | --- | --- | --- |
| AWS-01 | Authorized CMS access at cms.myexit.com | Blocked: CMS not provisioned | MFA editor succeeds; unauthorized/direct-origin access denied |
| AWS-02 | WordPress themes/plugins usable | Blocked: design is static preview | Selected theme/plugin compatibility matrix and export tests |
| AWS-03 | No-code page/blog editing | Blocked | Content manager creates/edits page and post through normal UI |
| AWS-04 | Draft saves do not deploy | Blocked | Save draft; verify no release or deployment event |
| AWS-05 | Publish to DEV generates/deploys static files | Blocked | CMS button produces checksum-bound release and successful DEV URL |
| AWS-06 | dev.myexit.com restricted to reviewers | Blocked | Authorized access; anonymous/unapproved/direct-CDN requests denied |
| AWS-07 | Automated verification against DEV | Blocked | Actual release-specific test report and failed-gate rejection |
| AWS-08 | Authorized production approval required | Blocked | Editor denied; approver allowed; environment policy inspected |
| AWS-09 | Approval bound to verified release | Blocked | Release/digest/actor/time audit, stale approval and tamper rejection |
| AWS-10 | Approved release promoted to myexit.com | Blocked | Same bytes/digest in DEV/PROD; authoritative DNS/TLS smoke test |
| AWS-11 | No unapproved content included | Blocked | New export invalidates approval; race and concurrent publish tests |
| AWS-12 | Production rollback works | Blocked | Restore prior release/config; smoke test; audit reason |
| AWS-13 | Public requests never hit WordPress/MySQL | Blocked for AWS; static preview has no backend | CDN/S3 requests only with network evidence |
| AWS-14 | Production survives CMS outage | Blocked | Stop CMS/database and verify public pages/assets remain available |
| AWS-15 | Marketing isolated from application | Planned; preview is separate | IAM negative-access tests and account/network/resource review |
| AWS-16 | No secrets in static files | Preview pattern scan passed; AWS export gate blocked | Full release export scanner plus manual artifact/security review |
| AWS-17 | SEO and analytics work | Preview intentionally noindexed; analytics disabled | Production canonicals/sitemap/structured data/consent/events; DEV exclusions |
| AWS-18 | Dynamic functionality independently secured | Not enabled | If approved: validation, abuse/rate tests, admin auth and retention |
| AWS-19 | Backups/restoration verified | Blocked | Recover database, files and configuration in isolation; measure RPO/RTO |
| AWS-20 | Costs/licenses documented | Core estimate and comparison recorded; final approval blocked | Access-provider quote, selected licenses, traffic assumptions, owner approval |

## Open approval decisions

- CMS/access: approve a small EC2/MariaDB host and the identity proxy/tunnel provider; confirm who can edit, administer and approve.
- Static export: prove Staatic Community or Simply Static Free integration before requiring a paid license. Test theme/editor compatibility and current advisories before installation.
- Budget: approve a traffic tier and all identity/plugin charges after the missing quote is resolved. The core cost model is not a spending authorization.
- DNS: confirm GoDaddy apex routing capability or approve an exact-record authoritative DNS migration. DEV zone delegation and app hostnames stay intact.
- Recovery: proposed daily application-consistent backups with 30-day retention, weekly offline/cross-boundary copy, RPO 24 hours and RTO 4 hours. These are proposed targets, not measured results.
- Public content and policy: approve final copy, brand mark, legal/privacy notices and production CTA behavior. Preview logo/artwork are editable SVG/CSS concepts.

The native MyExit applications are outside this separate marketing preview. No Android/iOS implementation, release testing or application parity completion is claimed. Future application-facing changes must follow the application's three-platform delivery rules.
