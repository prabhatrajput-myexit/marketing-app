# Preview verification evidence

**Current CMS/DEV implementation evidence is in [wordpress-setup-record.md](wordpress-setup-record.md).** The December 3 preview and December 7 read-only audit below are preserved historical records; their “not deployed” statements describe those earlier stages.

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
