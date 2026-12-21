# Environment links and content promotion

Updated December 21, 2026. This contract supplements [architecture](architecture.md), [operations](operations.md) and the dated [implementation evidence](wordpress-setup-record.md#dev-application-links--december-8-request). Future design is not deployment authorization.

## One CMS, independent static destinations

`cms.myexit.com` is the private authoring system. Publishing a WordPress page changes CMS content; **Publish to DEV** exports a complete snapshot of published content into an immutable release. Drafts are excluded. Each static environment selects its own release and can remain on an older version while CMS editing continues. Another WordPress server is not needed for each static destination.

| Environment | Marketing origin | `/go/app` destination | Access / indexing | Status |
| --- | --- | --- | --- | --- |
| CMS preview | `https://cms.myexit.com` | `https://dev.myexit.com/go/app` | Existing MFA/WordPress access, then DEV owner gate; noindex | DEV authoring helper |
| DEV | `https://dev.myexit.com` | `https://app.dev.myexit.com/valuation/step/1` | Owner review credential; noindex | Fixed step-1 route; December 8 visitor-journey delivery evidence linked below |
| PROD | `https://www.myexit.com` | Disabled, 404 on active guides release | Ten indexable pages on CloudFront | [Live, DNS and HTTPS verified](evidence.md#public-www-verification) |
| Apex | `https://myexit.com` | No app mapping | GoDaddy 301 to www without masking | [Homepage redirect verified](evidence.md#apex-forwarding), propagation in progress. Use www for nested links. |
| Another environment | Explicit owner-approved hostname required | Explicit verified application origin required | Define access and indexing first | Not configured; no inferred hostname or PROD fallback |

The application handles its own authentication. Marketing credentials/cookies are not transferred. Existing application deployments, DNS and data are outside this repository's authority.

## URL contract

- Marketing navigation and assets use root-relative paths. The release packager pins assets to `/releases/<id>/...` so older documents retain matching assets.
- The [deployed favicon](evidence.md#favicon-production-release) uses theme assets for the SVG, PNG icons at 16, 32, 192 and 512 pixels and the 180-pixel Apple touch icon. Pin all six links to the same release as the HTML. No root favicon route is required.
- WordPress theme 0.2.0 and later use `/` for both logo links. The header wordmark, full footer logo and theme stylesheet must ship under the same release as the HTML. Verify `wp-content/themes/myexit/assets/myexit-wordmark.svg`, `assets/myexit-logo.svg` and the theme root `style.css` in the packaged theme. Verified in the [December 21 private DEV deployment](evidence.md#hosted-branding-rollout).
- The homepage planning FAQ and shared footer link to `/privacy/`. The policy links home and to `/guides/`. The shared footer also links to `/guides/`, `/terms/`, `/cookies/`, `/disclaimer/` and `/contact/`. The policy pages use root-relative links and the same public metadata origin as other pages. The only email links are plain `mailto:` links to the owner-approved contact, support and privacy addresses at myexit.com. No message is sent by the website. No form, tracking parameters or geographic restrictions were added. The website policy covers marketing only. An app privacy link requires an approved destination. Public-facing wording does not change DEV access, robots or app routing.
- Canonical and Open Graph URLs use the public path on `https://www.myexit.com`. The theme omits both on the error page. Verify a missing page returns HTTP 404 at the edge.
- The guides-only launch has zero valuation links. The primary action opens `/guides/` and the footer links to the homepage planner. For a future approved application journey use only `/go/app` with a verified destination. The private DEV route remains available independently.
- The December 8 owner follow-up supersedes the discovery recommendation to hide unavailable store links: both store labels are visible as native disabled buttons, without destinations or handlers. The homepage `/#get-app` anchor is navigation to that explanatory section, not a store redirect. No store URL, analytics or production destination is activated. See [delivery evidence](visitor-journeys-delivery.md).
- DEV CloudFront checks the owner credential, approved Host, method and path before returning **302**, `Cache-Control: no-store`, `Referrer-Policy: no-referrer` and the fixed DEV application Location. GET/HEAD only; query parameters are discarded. Unknown `/go/` routes return 404. No open redirect, path forwarding or query-driven environment selection exists. Do not add fragments or tracking parameters to app links.
- CMS preview uses the same paths but hands off to the protected DEV route. Simply Static excludes `/go` from crawling so it never exports an application page or a redirect stub. A page cannot claim the reserved namespace. The release validator permits only exact `/go/app` anchors, still rejects missing local files, and rejects hardcoded MyExit application origins in export text.
- The sitemap uses the same www origin as canonical metadata. The production router rejects other hosts, accepts only GET/HEAD and strips cookies, authorization and query strings before origin delivery. Fragments stay in the browser. The apex forwarding service is separate. In the initial checks it dropped the homepage query and returned 404 for nested paths. Publish page links on www.
- APIs, OAuth callbacks and other future services require explicit environment configuration and receiver-side allowlists. A marketing app link does not change app authentication or callback registrations.

The DEV implementation uses `infra/dev/viewer-request.js.tftpl`, the WordPress theme, `wordpress/mu-plugins/myexit-publishing.php` and `scripts/release.py`. DEV OpenTofu ignores function code changes to preserve release selection. The DEV publisher changes only the release ID. Production OpenTofu manages the entire router in `infra/prod` and requires explicit activation inputs.

References: [CloudFront fixed redirect example](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/functions-tutorial.html), [Simply Static exclusions](https://docs.simplystatic.com/article/112-how-to-exclude-content-from-simply-static), [URL formats and absolute metadata](https://docs.simplystatic.com/article/97-how-to-replace-urls). The custom theme handles absolute metadata while enabling root-relative navigation.

## Promotion contract and implementation status

1. **Define the destination.** The private production bucket serves CloudFront through signed origin access. CloudFront has the issued certificate and www alias. The owner controls GoDaddy DNS. Production role and protected GitHub environment are future work.
2. **Version the environment configuration.** Record environment ID, marketing origin, fixed `/go/app` target, router version/digest, access/indexing/header policies, optional public API/analytics settings, and a configuration digest. Secrets stay outside that public record. An unknown environment or missing mapping fails closed.
3. **Prepare production-capable content before review.** The dashboard defaults to a private export. The explicit WordPress CLI call `myexit_start_export(true)` selects `public-guides`. Packaging checks the page list, disabled app links, www metadata and sitemap. It prepares the public robots file and ten indexable pages before freezing. The error file stays noindex. DEV authentication and noindex headers remain in force.
4. **Freeze and test on DEV.** Export once, validate and store the manifest/archive under an immutable release ID. Bind evidence to its SHA-256 digest and the tested configuration. Test content, links, accessibility, export failures and environment-specific routing. Later CMS edits cannot change these frozen files.
5. **Approve an exact release/configuration pair.** Record approver, timestamp, source revision, release ID, manifest digest, target environment and configuration digest. A new DEV release invalidates outstanding approval under the existing plan. Require re-review for a changed target/configuration. Checks alone do not constitute production approval.
6. **Promote without rebuilding.** The manual [staging procedure](operations.md#production-staging) verifies active DEV status and stages the same bytes. OpenTofu checks the manifest and configuration digests before selecting a release. A separate environment-bound Actions job, independent approval enforcement and concurrency control across DEV and production remain future work.
7. **Verify and record.** Check actual target hostname/TLS, content, `/go/app`, access restrictions, indexing and origin protections. Record release/config digests, actor, workflow run, previous pair and outcome. On failure, restore the previous verified pair; retain its files for rollback. New environments follow the same contract with explicit mappings, not copied PROD defaults.

There is no production publish button, approval registry or promotion workflow. Digest checks establish consistency. An operator must separately verify approval and check for a newer DEV release before activation.

## Every-task check

`AGENTS.md` requires a URL-impact classification on every task. When affected, use the versioned [environment URL skill](../.agents/skills/myexit-environment-urls/SKILL.md), inspect this contract and the implementation, and update both evidence and durable knowledge. The same skill is installed in the owner's local Codex skills directory for reuse. Keep that installed copy aligned with the versioned source when updating the skill.
