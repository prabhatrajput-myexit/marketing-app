# Preview verification evidence

## Favicon preview

December 21, 2026. URL impact covers the WordPress icon links and exported theme assets only. The local candidate extracts the navy X and blue arrow from the supplied RGB wordmark. The white background keeps the navy visible on dark browser tabs. No header, footer, app routing, indexing or DNS changes.

Local Simply Static release `20261221234908-99bace90f3a59e14` passed validation and verified unpack with 25 files. Chrome decoded all six versioned icons on all eleven exported HTML files, including the error document. The assets matched the theme files byte for byte. WordPress PHP lint, npm checks and build, 32 Python tests and ten router tests passed. Tab and home screen mockups are illustrative. No native device verification or hosted publication at preview time.

## Apex forwarding

December 21, 2026, 23:25 UTC. URL impact covers the owner’s GoDaddy permanent homepage redirect to `https://www.myexit.com`. The release and CloudFront configuration are unchanged.

- Both authoritative nameservers and two public resolvers returned the new apex records. Only the apex A set changed among the original exported record sets. No mailbox delivery test was performed.
- Both new addresses returned 301 on the homepage and reached the correct HTTPS site. Intermittent responses still used the previous HTTP destination. With the new address Chrome reached www over HTTPS and opened Guides. A cached connection still led to the parked lander. Full propagation remains unverified.
- The new forwarding service dropped the test query on the homepage. Nested guide and privacy paths returned 404 at the apex while the corresponding www pages returned 200. Keep www for published page links. Recheck after propagation.

## Public www verification

December 21, 2026, 23:21 UTC. URL impact covers the owner’s public www CNAME and verification of production delivery. No change to the [activated release or configuration](#production-activation-before-dns-cutover), CMS, DEV, app, mail or nameservers.

- Both GoDaddy authoritative servers, Google and Cloudflare resolvers returned the intended www CNAME. All 25 pre-existing DNS values still matched the private snapshot. A local resolver continued to serve the previous parking page during propagation.
- Using public Google DNS over HTTPS without an address override, all 20 HTTPS objects matched their frozen SHA-256 values. The homepage returned 200 and the disabled valuation route returned 404. Chrome without a host override negotiated TLS 1.3 and passed the page, navigation, layout and policy checks again.
- The apex still returned HTTP 200 on HTTP and HTTPS at this check. Domain forwarding remains a separate owner action. Recheck the root, a nested URL and other DNS records after forwarding.

## Production activation before DNS cutover

December 21, 2026. URL impact covers production HTTPS, www routing and delivery of the frozen pages, assets and search metadata. The owner requested continuation of the single staged guides and policies deployment after adding the validation records. This instruction applies to the [staged pair](#guides-and-production-staging) only. The operator recorded this scope at 23:16 UTC. Source `8eb13c0` and staging tooling `81482b5`. GoDaddy traffic changes remain with the owner.

- Both authoritative nameservers and two public resolvers returned the correct validation CNAMEs. The 25 existing DNS values checked against the export still matched both nameservers. ACM issued the certificate at 23:15 UTC. CloudFront attached only www. HTTPS with a connection override verified the previous closed state (503 with noindex) before activation.
- Rechecked active DEV and the production readback of all 20 objects plus the manifest. The reviewed plan changed only the active release. At 23:19 UTC the marketing SSO operator activated `20261221230225-edb0ed072430cc37` with manifest SHA-256 `371cea25c0d1f28436afaf19a3c244be26276e5820c9f77c39c2bbf86e53fe19` and configuration SHA-256 `52a479bdf0c55dc18d839c5a51c3957ebe32c66c4ba57f7625a21ea57672332f`. The distribution reported deployed. A subsequent plan with the same private inputs found no changes.
- Before the public CNAME, curl and Chrome connected to CloudFront using the real www hostname and normal TLS verification. All 20 HTTPS objects matched their manifest digests. HTTP on the guides path redirected to HTTPS with a 301. Missing paths returned a noindex 404. The disabled app route, including with a destination parameter, and unknown go paths returned 404 without redirects. Direct S3 and distribution host requests returned 403. Anonymous DEV returned 401 and CMS admin redirected to sign-in with noindex.
- Chrome used TLS 1.3. Verified the ten pages and exported error file across eight desktop browser widths from 320 to 1440 CSS pixels, including navigation, logo links, planner, guides, policy and contact links, disabled store controls and zero app links. The first rapid navigation canceled the favicon request. A repeat allowing initial load and explicitly decoding the icon passed. Repository checks, build, 32 Python tests and ten router tests passed.
- At this check www had no public address and the apex was parked. Public DNS, root forwarding, physical device checks, mailbox delivery, policy review and operational recovery acceptance remain separate. The previous router served 503. For emergency closure keep `attach_domains=true` and clear the selected release with a reviewed plan. No previous live production content exists.

## Guides and production staging

December 21, 2026. URL impact covers guide navigation, the planner anchor, disabled valuation links, www canonical and social URLs, sitemap, robots, export, production routing and the planned GoDaddy apex redirect. The owner selected www, guides and policies while the app is unavailable. No application, API, callback, email or DNS changes. No tracking or form added.

- [Source CI](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50920635021) passed on `8eb13c0`. Ten hosted page backups and prior source were saved before the checked update. All ten pages matched the reviewed copy. CMS bundle SHA-256 `4a22317c171d164dc7ffbce50c09e64417e78158b333efab57ec29b1129615fd`.
- [DEV publication](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50920765755) deployed `20261221230225-edb0ed072430cc37` with manifest SHA-256 `371cea25c0d1f28436afaf19a3c244be26276e5820c9f77c39c2bbf86e53fe19`. All 20 DEV objects matched the checked archive. The workflow checked authenticated delivery. CMS status was deployed and both timers were active. Anonymous DEV checks returned 401 with noindex and CMS redirected to its sign-in gateway.
- Chrome replayed the local and hosted exports at eight widths from 320 to 1440 CSS pixels. Replayed the hosted archive locally with the planned www origin and production content security policy. All eleven HTML files passed layout, logo, disabled store and zero app link checks. Verified mobile navigation, guides, planner, policy pages and email targets. Ten pages are indexable in the frozen bytes. The error file stays noindex. DEV remains protected by edge headers.
- Private production storage has versioning, encryption, public access blocks and a distribution-only origin policy. Direct anonymous reads of the staged home object and default distribution hostname returned 403. Two staging runs verified the 20 objects and manifest without rebuilding. The bootstrap router has no selected release or public alias. The GoDaddy export matched the existing DNS data on both authoritative servers. Both public web names still showed parking pages and certificate validation was pending.
- Candidate configuration SHA-256 `52a479bdf0c55dc18d839c5a51c3957ebe32c66c4ba57f7625a21ea57672332f`. OpenTofu validation and formatting passed. The unapplied candidate plan checked the stored manifest and proposed certificate validation, the www alias with TLS and the release selector. Separate plans with changed manifest and configuration digests each failed the approval precondition. This records a candidate only. No public activation or exact-pair sign-off is recorded.
- Tests include 32 Python checks and ten router checks. Physical phones, authenticated dashboard review, mailbox delivery, policy approval, production HTTPS, origin delivery through www, forwarding, recovery and alert delivery remain unverified. See the [launch checklist](production-launch-checklist.md) and [manual runbook](operations.md#production-staging).
- For CMS recovery check for newer edits first. Restore affected source and page fields from the guides migration backup together. The previous DEV release was `20261221224739-2743e301ea3789eb` with valuation links. Keep it private. No production release has previously been active.

## US policy and contact pages

December 21, 2026. Owner confirmed My Exit, Inc., the United States only and the contact, privacy and support mailboxes. URL impact covers four new root-relative pages, updated website privacy content, shared footer links, email links, canonical and social metadata, sitemap, export and restricted DEV delivery. No app, API, callback, production DNS, geographic access or indexing changes.

- [Source and CI](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50918040354) passed on `207e9d8`. Local checks included `npm run check`, `npm run build`, 26 Python and six router tests, PHP lint and diff checks. Real local WordPress export `20261221224631-f4c1347b5e54f6d0` passed prepare and unpack. Hosted preflight confirmed all six previous pages and verified their backup. The migration updated privacy and added terms, cookies, disclaimer and contact. All ten pages matched the reviewed titles, descriptions and bodies. Rerunning the dry run found zero changes.
- [DEV publication](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50918167408) deployed `20261221224739-2743e301ea3789eb` at 22:48 UTC. Manifest SHA-256 `8fc12cae1a4530fd70be51cdad0798f9954fa44284d456aafce3cd22ef8cf7c5`. Private CMS source bundle SHA-256 `7f994c3b7dfbaa18a305d72cfdf511a7ca4e20eca998d7f83127ff64c0a129ea`. All 20 site objects matched the verified hosted export. Ten sitemap URLs matched the published pages. Eleven HTML files including 404 retained noindex, disabled store controls and 25 app links in total. The live router changed only its release ID. CMS status was deployed and both timers were active.
- Chrome replayed local and hosted archives at eight widths from 320 to 1440 with no horizontal overflow. Checked all five footer destinations, email labels and targets, logo navigation, menu, FAQ to privacy to guides path and canonical URLs. Actions verified authenticated DEV homepage delivery. Anonymous homepage, policy pages, contact, guides, app route and a logo returned 401 with noindex. CMS admin still redirected to Cognito with noindex.
- No emails sent. A domain MX record was present. Delivery, monitoring, retention, legal approval, public address, app privacy notice, owner dashboard review, replacement-host selection, physical devices and production acceptance remain unverified. See [owner decisions](production-launch-checklist.md#decisions-the-owner-needs-to-make).
- Rollback preparation only. Check for newer edits first. The host’s `/var/lib/myexit-deploy/policies-20261221/` holds `pages-before.json` and `before.tar.gz`. Restore only affected files and privacy fields, unpublish only the four pages created by this migration, and restore the saved DEV routing for `20261221224018-f2906d95d3a71ade` together. Retain immutable release files. No rollback performed.

## WordPress launch copy and privacy review

December 21, 2026. URL impact includes privacy and guide navigation, page titles, descriptions, static export and private DEV publication. No change to app routing, APIs, callbacks, production DNS, data collection or indexing permissions.

- [Branding CI](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50916088167) passed on `8c43a55`. [Content CI](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50916709989) passed on `92495ae`. The six published page bodies, titles and descriptions matched the previous seed before the hosted migration. Backups matched all six. The migration verified all changes on readback, then reported zero pending pages. Fresh setup uses the same reviewed replacements.
- Local `npm run check`, `npm run build`, PHP lint, 25 Python tests, six Node router tests and diff checks passed. Local export `20261221223915-737a405873232c48` passed prepare/unpack. The static npm build is separate from WordPress.
- [Private DEV publication](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50917063535) activated `20261221224018-f2906d95d3a71ade` at 22:42 UTC. Manifest SHA-256 `4b458f4b9faa362008efa98dd4d2fe39990e0b5709ea880fb4708e5f93f9c7e3`. Hosted CMS source bundle SHA-256 `49c28bfd2f16c30758baa993b3ae76983ce026b912fcfa49d8ba55d73a005436`. All 16 site objects matched the verified hosted archive. WordPress received the deployed status and both publishing and backup timers remained active. The router differed only by release ID. Seven HTML pages retained noindex, disabled downloads and 17 app links in total. Robots still disallows crawling.
- Chrome replayed the local and hosted exports at widths from 320 to 1440, including the FAQ to policy to guides path, footer privacy link, logo navigation and menu. Rapid test navigation initially canceled a lazy footer image request. Waiting for the image to decode before leaving each page passed on replay. No page overflow observed. Actions checked authenticated homepage delivery. Anonymous DEV home, privacy, guides, app route and logo checks returned 401 with noindex. Anonymous CMS admin redirected to Cognito with noindex.
- Remaining limits include owner dashboard review, production app acceptance, privacy approval, replacement-host source selection, physical-device testing and the [launch checklist](production-launch-checklist.md#decisions-the-owner-needs-to-make). No live owner browser session, native tests or production changes. Website policy wording is a draft for owner review.
- Rollback preparation only. The host’s `/var/lib/myexit-deploy/copy-20261221/` contains `pages-before.json` and `before.tar.gz`. Check for later edits, restore only affected page fields and source files, and restore the matching routing for prior release `20261221223223-07bd8e132ed5a412`. Keep immutable releases available. No rollback performed.

## WordPress branding and launch review

December 21, 2026, America/New_York. Starting source `5f9e106`. URL impact covers header/footer home navigation, theme assets, 404 metadata and static export. DNS, public indexing, production app routing and deployment are [planned](production-launch-checklist.md). No change to the app, APIs, authentication callbacks, tracking or environment mappings.

- WordPress theme 0.2.0 uses the supplied no-tagline RGB SVG in the header and full RGB SVG in the footer. Both unpacked files matched their originals byte for byte. No separate square logo was supplied. The existing favicon remains. The theme corrects duplicate Gutenberg spacing in grid/flex rows, keeps the short-screen menu scrollable and gives footer links at least 44 CSS pixels of height.
- Local Simply Static export `20261221222035-43b03d287480b8bf` passed release preparation and verified unpack. The manifest SHA-256 was `4bf9d06f37212db201f53252fdf328a9e6217b1f4048b284bb1b8be169abaef9` for 16 files, 233606 bytes. All seven HTML pages retained versioned logos, private noindex and disabled store controls. The six canonical URLs matched the sitemap. The 404 omitted canonical and Open Graph URL tags, and a missing local WordPress path returned HTTP 404. The export still disallows crawling.
- Chrome on macOS opened local WordPress and exercised the unpacked export using local request interception for release paths. All seven pages loaded both logos without horizontal overflow at 320, 390, 601, 768, 851, 960, 1101 and 1440 CSS pixels. Checked logo home navigation by click and keyboard, the mobile menu, Get the app anchor, privacy link and short landscape menu scrolling at 740×320. No page errors or failed requests in the final run. These are responsive browser checks. Physical phones, native clients and screen readers were not tested.
- Local CMS preview returned 302 to the protected DEV route without the supplied query. The export retained 17 portable valuation links. Anonymous hosted checks returned 401 for DEV and its app route, and 302 to Cognito for CMS admin, with noindex headers. Both public marketing hostnames returned HTTP 200 with a script targeting `/lander`. Both authoritative DNS servers returned zero A and AAAA answers for `app.myexit.com`. Recheck before launch.
- Local theme PHP lint, 23 Python tests, six Node router tests, `npm run check`, `npm run build` and `git diff --check` passed. The npm scripts cover the separate static prototype. WordPress checks above used the actual local CMS and export. The initial local review ended with an expired AWS session. The owner renewed access for the private rollout below.

### Hosted branding rollout

December 21, 2026. After AWS SSO renewal the marketing account, CMS host, previous theme checksums, unchanged WordPress content revision and empty pending queue were verified. The existing host received only the four updated theme files and two new logos. The six file checksums and PHP syntax passed. Neither database content nor access settings were changed.

- [GitHub Actions publication 50915477163](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/50915477163) deployed `20261221223223-07bd8e132ed5a412` to restricted DEV at 22:33 UTC. Manifest SHA-256 `d5c230ae4ac5a2eb7570d4c132c9a99b7077d7d8bc30df7cb51f6fac5d747e1a`. The workflow’s authenticated HTTPS homepage check passed. All 16 DEV objects matched the verified hosted archive byte for byte. The live router changed only its release ID. The CMS worker wrote back `deployed`, and the publishing and backup timers remained active.
- Chrome repeated the seven-page responsive checks using a local replay of that hosted archive, including both logo links and the short landscape menu. Anonymous DEV homepage, app route and release-specific logo requests returned 401 with noindex. CMS admin returned 302 to Cognito with noindex. No authenticated dashboard walkthrough, live interactive owner session, physical device test or production change was performed.
- The private source bundle SHA-256 is `83fb8d1979b21d61a9e3cca84bd69577a170f4c36e6d9f1d4deee82a07544ff6`. It includes the new theme. The Actions checkout identifies the existing publisher, while this bundle identifies the CMS files. Source was subsequently pushed as `8c43a55`. Future replacement-host bootstrap selection remains open under L12.
- Rollback preparation only. Restore the four theme files from the host’s `/var/lib/myexit-deploy/branding-20261221/before.tar.gz`, remove only the two newly introduced theme SVGs after restoring templates and restore the saved DEV routing for release `20261209003144-e833d3d39399d086`. Retain release assets and verify restricted access, CMS and publishing. No rollback drill performed.

## Historical preview evidence

**Earlier CMS/DEV implementation evidence is in [wordpress-setup-record.md](wordpress-setup-record.md).** The December 3 preview and December 7 read-only audit below are preserved historical records; their “not deployed” statements describe those earlier stages.

The December 8 follow-up authorizes direct valuation entry and **visible disabled** store buttons, superseding the discovery proposal to hide unverified stores. [Visitor-journey readiness, actual checks and DEV rollout](visitor-journeys-delivery.md) is the current delivery record. The original Sites design remains a separate historical preview.

Executed December 3, 2026, on the owner's macOS workspace. This verifies the private static design preview only. The AWS platform acceptance ledger remains open in `implementation-plan.md`.

| ID | Requirement / source | Implementation | Actual verification and observed result | Result |
| --- | --- | --- | --- | --- |
| P-1 | MyExit-themed marketing site; owner request | site/index.html, site/assets/style.css, mark.svg | Inspected existing blue web/native theme. Reviewed complete rendered desktop homepage at 1440×1000 and mobile hero at 390×844 in Codex browser; coherent blue/navy design, content and graphics rendered | Passed |
| P-2 | Working, accessible preview interactions; owner request | site/assets/site.js; guides; FAQ details | Browser exercised planner default and all three choices; tailored text/guide links changed; Escape closed modal and restored opener focus. FAQ opened. Mobile nav opened, resource link closed menu, guide loaded and Back returned. No console errors captured | Passed |
| P-3 | Static validation and build; brief section 19 | scripts/check.mjs, scripts/build.mjs, CI workflow | npm run check: 12 files, 57 internal links/assets, 53.5 KiB total passed. npm run build: dist generated. HTTP homepage returned 200. No runtime dependencies or external assets | Passed |
| P-4 | Separate requested GitHub repository | .git and GitHub remote | Repository was empty; owner CLI authentication and admin/push permission confirmed. Push succeeded to main at 6cb172cf7f41770907985419489c052219ac625e; GitHub Actions run 47205598003 passed; see release.md | Passed |
| P-5 | Owner-private deployed preview; explicit owner decision | .openai/hosting.json and Sites | Sites owner-private deployment succeeded for the exact source/archive; see release.md | Passed |
| P-6 | Architecture-first AWS plan; supplied brief | architecture.md, costs-and-plugins.md, operations.md, implementation-plan.md | Read-only identity/inventory/DNS audit, OpenTofu review, pricing API and official plugin/pricing sources; proposal distinguishes unknowns and approval gates. No apply or DNS write performed | Passed for plan; AWS acceptance blocked |

## Browser coverage

- Codex in-app browser on macOS; explicit viewport checks at 320, 390, 768 and 1440 CSS pixels reported document scrollWidth equal to viewport width. These are responsive web checks, not Android/iOS native device runs.
- Desktop: primary CTA, all planning options, Escape dismissal/focus return, FAQ expansion.
- Mobile: navigation open/close, anchor navigation, guide navigation, browser Back, contextual planner choice.
- Reviewed full-page desktop screenshot and mobile hero screenshot in the browser tool. The session transcript holds observations; screenshots are not added as personal-machine captures to the public repository.
- Fixed during inspection: mobile menu accessible name was not reset on dismissal; lower CTA eyebrow needed higher contrast; a hidden mobile line break needed an explicit space. Targeted recheck passed: menu returned Open navigation/expanded=false; computed eyebrow color was rgb(184, 204, 231). An observed modal reverse-Tab focus escape was fixed with explicit first/last wrapping; reverse Tab focused the guide link, forward Tab returned to Close, and Escape dismissed the dialog.

## Platform boundaries

| Criterion | Web | Android native | iOS native |
| --- | --- | --- | --- |
| P-1 | Passed responsive layout inspection | Blocked for native-parity claim: no native marketing surface implemented or exercised | Blocked for native-parity claim: no native marketing surface implemented or exercised |
| P-2 | Passed browser interaction checks | Blocked for native-parity claim: responsive browser is not native evidence | Blocked for native-parity claim: responsive browser is not native evidence |
| P-3 | Passed static checks/build | Not applicable: no Android bundle/source/contract changes in this repository | Not applicable: no iOS bundle/source/contract changes in this repository |
| P-4 | Git source publication tracked separately | Not applicable: source publication has no native runtime behavior | Not applicable: source publication has no native runtime behavior |
| P-5 | Private web hosting publication tracked separately | Not applicable: no native binary deployment requested or performed | Not applicable: no native binary deployment requested or performed |
| P-6 | Architecture proposal, not implementation | Not applicable: no native behavior/contract changes proposed in preview | Not applicable: no native behavior/contract changes proposed in preview |

The application AGENTS.md governs the separate MyExit application checkout. Its three-platform completion gate is not claimed by this independent marketing preview. No application durable platform coverage changed, so its wiki/parity files remain untouched. The new repository carries its own durable knowledge. Full platform completion, native parity, independent review, public launch and AWS deployment are not claimed.

## Additional checks and limits

`pnpm test:workflow` in MyExit: **28 passed, 0 failed**. This checks the existing application ticket validator only; it does not validate the marketing UI. No application database or runtime test suite was started or reset.

The new repository has no pre-existing PR/base commit. The application `pnpm check:workflow --body ... --base ... --head ...` gate cannot establish marketing acceptance against an empty unrelated repository; a separate application PR was not fabricated. Any future MyExit application change must supply that gate and all native evidence.

No Lighthouse score, full WCAG audit, physical-device test, CMS export test, backup restoration, AWS security validation, production analytics, release approval enforcement or independent reviewer signoff is claimed. Static secret-pattern scanning is a useful gate, not a guarantee that all possible secrets are detectable. See the full blocked AWS acceptance ledger.

## December 7 status audit

The later free-software/Actions follow-ups changed the plan to Simply Static Free + a custom completion adapter + GitHub Actions/OIDC. Vendor free-export documentation and official GitHub billing/OIDC guidance were checked. AUD-4 records the plan verification; SSDEV-11 remains blocked until implemented and tested. No plugin, workflow or cloud resource was installed by this documentation revision.

The [WordPress + Simply Static status and DEV plan](wordpress-simply-static-plan.md) records the current read-only audit, refreshed AWS inventory, acceptance criteria and access limits. Local `npm run check` and `npm run build` passed; remote main remains `251497076dc7f8eed2a24e2352d8c026c24ec94c` with successful CI. Sites publication remains active and owner-private. Marketing AWS has only its bootstrap state bucket/lock in the inspected scope; no CMS, distribution, certificate or DEV apex A/AAAA record was found. WordPress/export/publishing/recovery criteria remain blocked. This documentation update did not deploy infrastructure or rerun browser/native flows. Earlier browser evidence above retains its original scope/date.

## December 8 CMS sign-in investigation

Owner callback failures and the initial enrollment recovery are tracked in [the implementation record](wordpress-setup-record.md#december-8-owner-sign-in-investigation). The new local enrollment helper has ten passing security/cleanup tests and a successful read-only AWS preflight. TOTP preference and owner-group activation are verified by live AWS readback. Owner confirmed reaching WordPress login after fresh Cognito sign-in; gateway AuthSuccess includes marketing-owner. WordPress dashboard/publishing UI is still not claimed. No native/application or production change is included.

## DEV environment links — December 8, 2026

- URL-01/02 local checks: 23 Python tests and six Node router tests pass. Cases include fixed DEV GET/HEAD redirect, anonymous/wrong credential/wrong host/method refusal, discarded query injection, unknown `/go/` paths, exact virtual anchor validation, exported namespace collisions and hardcoded application origins.
- `npm run check`, `npm run build`, `git diff --check` and PHP syntax checks in the existing pinned local WordPress container pass.
- Actual Simply Static export `20261208235848-bcf3ab2aeeb8779a`: prepare/unpack checksum verification passed for 12 files, seven HTML pages and 14 `/go/app` links; no `go` directory exported. Guide paths remain crawlable. Manifest SHA-256 `2af62c7730f33516106b92090662e2520b9bd422e3d39566785141926ebb2542`.
- In-app browser on local CMS: header/footer links visible, desktop layout checked at 1280 and 900 pixels, mobile menu checked at 390×844. Keyboard Enter on Open app navigated to the protected DEV route; the unauthenticated browser stopped at its gate. Footer tab order reaches Preview privacy. These are web browser checks, not native Android/iOS tests or proof of an authenticated live redirect.
- URL-03/04: environment/promotion contract added; AGENTS requires URL-impact classification for every task; versioned and locally installed `myexit-environment-urls` skill both passed the skill validator. Validator dependency PyYAML was installed in an isolated temporary virtual environment.
- Live DEV rollout passed: [publication 48192816277](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/48192816277), release `20261209000359-0b82c7e33a1cf76c`. Authenticated HTTP checked all seven pages/14 links and the fixed redirect; negative access/query/route checks passed. Direct browser navigation confirmed the DEV app landing page renders. [URL-01…04 acceptance and rollback references](wordpress-setup-record.md#url-0104-acceptance-and-rollout) record exact evidence and limits. Production remains excluded.
