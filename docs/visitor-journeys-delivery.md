# Valuation entry and disabled store buttons

December 8 follow-up: the owner requested merging this delivery into `main` and a separate go-live document. The [production launch checklist](production-launch-checklist.md) consolidates open work, roles, dependencies, QA and release/rollback gates. This follow-up authorizes the source merge, not production deployment. The disabled-store decision remains unchanged.

## Readiness

| Field | Record | Source |
| --- | --- | --- |
| Ticket | Supplied visitor-journey discovery request and follow-up: “I want button there not hidden … disabled so that no one can click and implement this” | Owner chat |
| Ticket revision | December 8, 2026 America/New_York; exact message timestamp unavailable. The follow-up authorizes the DEV first release and supersedes hiding unavailable store buttons. | Owner follow-up |
| Inspected commit | `6a5b81893d8234a628ee8109257cf1db4e54f1fa`; clean marketing worktree | Git readback |
| Who | Business-owner visitors, sole WordPress editor and DEV reviewer | Owner request |
| What | AC-1 direct valuation CTAs; AC-2 visible, genuinely disabled Apple/Google buttons; AC-3 accessible responsive placement; AC-4 truthful CMS content and static export; AC-5 DEV-only routing/release and knowledge. No production, store activation, analytics, application code, users or paid services. | Approved first-release plan with revised unavailable state |
| When | Implement and validate locally, then update existing CMS and publish a complete DEV export | Existing CMS-to-DEV workflow |
| Where | Marketing theme header/footer and CSS; homepage/guide/privacy CMS content; fixed `/go/app` edge destination. Native application clients are independent and unchanged. | Theme, seed, publishing plugin and environment contract |
| Why | Make starting a valuation explicit and show both mobile store options without allowing an unverified download | Owner request |
| How | Preserve CMS edits through checked replacements and backups; semantic disabled buttons without links/handlers; existing checks, real static export and desktop/mobile-browser/keyboard verification; restore prior theme, content and router/release for rollback | Operations and environment contract |

URL impact: application navigation now lands at DEV `/valuation/step/1` through the existing `/go/app` route. The store controls contain no URL. Same-site anchors remain portable; access, query-discard, indexing and production boundaries stay in place.

## Findings

| Status | Finding | Source | Blocking |
| --- | --- | --- | --- |
| Verified | Existing primary buttons open the educational planner; header/footer Open app links go to the app homepage | Prior browser audit and current theme/router |
| Verified | Fresh Incognito DEV step 1 requires no sign-in and mobile-width selection advances | December 8 discovery evidence in owner chat |
| Verified | CMS content is managed separately from seed files; hosted pages have different IDs than local pages | Read-only local/SSM WP-CLI page inventories |
| Verified | Marketing AWS account and SSM host are accessible; local CMS is already running | STS/SSM/Docker checks |
| Unknown | Public store listing identity and availability | Discovery: Apple bundle lookup had zero results; Google package lookup returned 404 | No: owner explicitly requests disabled controls |
| Unknown | Full OTP/result delivery and production hosting | Application migration record and discovery | Blocks public production launch, outside this DEV delivery |
| Verified | No application or native behavior/contract changes are needed for marketing-only links and disabled controls | Separate marketing AGENTS and architecture |

## Acceptance evidence

| ID | Requirement and source | Implementation | Verification | Result |
| --- | --- | --- | --- | --- |
| AC-1 | Start my valuation in header, hero, closing, footer and understanding-value guide; approved plan | Theme header/footer, checked homepage/guide changes, fixed edge target | Local export shows four homepage links and three understanding-value links; six router tests pass. Live header click renders DEV step 1; live guide displays the contextual CTA. | Passed |
| AC-2 | Both exact store labels stay visible and cannot activate; revised owner instruction | `myexit_store_buttons` shortcode/footer renderer; native disabled buttons without href/handler | Local pointer clicks do not navigate and `isEnabled()` is false. Live DOM/AX confirms all four homepage controls disabled without href; live Tab skips them to footer home. | Passed |
| AC-3 | Desktop/mobile placement and accessible keyboard behavior; original request | Existing button styles plus `assets/store-buttons.css` | Local desktop, 390×844 and 320×740 plus live desktop/900×900/390×844. Visible labels, 52px buttons, document width equals viewport, menu anchor closes menu and reaches section. Heading/status contrast corrected and rechecked. | Passed |
| AC-4 | Preserve editable CMS content, correct stale claims, export complete release; original request | Guarded migration, same replacements in initial seed, CMS revisions/private backups | Local/hosted preflight five pages, update five, then dry-run zero. Seed regeneration identical. Local export prepare/unpack and hosted export validation pass; live guide reflects updated copy and disabled footer controls. | Passed |
| AC-5 | DEV-only fixed destination, access/indexing and recorded release/rollback; environment contract | Fixed DEV step 1; credentials preserved; previous release retained | Six router tests; AWS anonymous 401; LIVE code exact match after activation. Browser query injection still lands on fixed step 1 without parameters. Anonymous marketing and router HTTP 401 with noindex/no-store. Published release/run and rollback references below. | Passed |

Native Android/iOS runtime evidence is not claimed. This independent marketing delivery does not change either application client; browser responsive checks must never be reported as native passes. Production and complete application valuation acceptance remain open.

## Knowledge and release outcome

Local checks: `npm run check`, `npm run build`, `python3 -m unittest discover -s tests -p 'test_*.py'` (23 passed), `node --test tests/*.test.mjs` (6 passed), theme/migration PHP syntax in the pinned CMS runtime, and `git diff --check`. The static prototype check/build alone does not validate WordPress; the actual CMS export was separately prepared and unpacked.

Local export `20261209002822-73ac3b103db59988`: 13 files, manifest `2bb6680741011633b548e4d9aab55a2c32015866cc7707dba89f87172513adec`. No shortcode leaks; homepage contains four disabled store buttons, each other exported page two; portable app links and versioned new CSS survive export.

Hosted SSM update `f22bee88-1735-47f3-ba0d-9b5ebcb751b9` verified old/new file checksums and backed up five page contents and existing changed files before updates. Source bundle `90483118874442d23f9eaabca6f10dc2bd5ee21725904d1d02b2d5765cf748f2` is saved in private bootstrap storage. Existing-host deployment uses reviewed SSM updates; a future bootstrap must select this bundle or a newer reviewed one, not an older saved source selection.

Hosted export `20261209003144-e833d3d39399d086`: 13 files, manifest `faa1b8ae1c55d58373df1ab62c572a74b6ecd1b32333192a5b157056d498409f`. Queued through the existing worker; [DEV publication run](https://github.com/prabhatrajput-myexit/marketing-app/actions/runs/48197050415) completed successfully using the normal manual fallback. Deployed December 8, 2026 at 19:33 America/New_York (00:33 UTC December 9). Source revision `7dbe87c2-d917-49df-82f5-1dff396aadaa`; final router SHA-256 `acc23d80eab82951300f3030c4a2d17997cba7a206480277b879b0a9ebe1ec69` matches the current template with the deployed release and unchanged auth digest. The publisher status's `source_commit=6a5b818...` identifies the unchanged publisher workflow revision; the updated CMS source is identified by the separate immutable source bundle above.

Live browser smoke: header valuation link reaches `/valuation/step/1` and renders the industry question; query-injected `/go/app` still reaches the same fixed URL without query parameters. Understanding-value guide shows its contextual CTA and disabled footer buttons. Homepage desktop, 900px and 390px checks show updated navigation, visible disabled labels, versioned CSS, no horizontal overflow and working mobile `Get the app` anchor. All four store buttons have `disabled`, no `href`, and 52px height; keyboard navigation skips them. Local pointer attempts did not navigate. Actual browser observations/screenshots are in this task transcript; these are responsive web checks, not physical-device/native evidence.

Rollback: previous content/files are under `/var/lib/myexit-deploy/visitor-journeys-20261208/` on the CMS host. The previous router is in ignored `.private/visitor-journeys/live-before.js`; it selects release `20261209000359-0b82c7e33a1cf76c`. Restore those files and only the backed-up page contents (not the database), then restore the previous router/release together under the marketing account guard. Remove newly introduced theme assets/scripts only if performing a full feature revert. Keep immutable release files. No rollback drill or independent human review is claimed.

Knowledge updated: operations explains the disabled state and shortcode/editor workflow; environment contract records step-1 routing and no store URLs; architecture records the owner's superseding decision. This record holds actual implementation evidence. Application knowledge is unchanged because no application/native capability or contract changed. The prior discovery run passed `pnpm test:workflow` (28/28); no application PR/base/head exists for `pnpm check:workflow`, and no application acceptance is claimed from this marketing change.
