# Environment links and content promotion

Updated December 21, 2026. This contract supplements [architecture](architecture.md), [operations](operations.md) and the dated [implementation evidence](wordpress-setup-record.md#dev-application-links--december-8-request). Future design is not deployment authorization.

## One CMS, independent static destinations

`cms.myexit.com` is the private authoring system. Publishing a WordPress page changes CMS content; **Publish to DEV** exports a complete snapshot of published content into an immutable release. Drafts are excluded. Each static environment selects its own release and can remain on an older version while CMS editing continues. Another WordPress server is not needed for each static destination.

| Environment | Marketing origin | `/go/app` destination | Access / indexing | Status |
| --- | --- | --- | --- | --- |
| CMS preview | `https://cms.myexit.com` | `https://dev.myexit.com/go/app` | Existing MFA/WordPress access, then DEV owner gate; noindex | DEV authoring helper |
| DEV | `https://dev.myexit.com` | `https://app.dev.myexit.com/valuation/step/1` | Owner review credential; noindex | Fixed step-1 route; December 8 visitor-journey delivery evidence linked below |
| PROD | `https://myexit.com` | Unset until verified; candidate valuation entry `https://app.myexit.com/valuation/step/1` | Public marketing; approved indexing/copy | Planned only; no route, bucket, role or workflow provisioned; see [launch checklist L02/L07](production-launch-checklist.md) |
| Another environment | Explicit owner-approved hostname required | Explicit verified application origin required | Define access and indexing first | Not configured; no inferred hostname or PROD fallback |

The application handles its own authentication. Marketing credentials/cookies are not transferred. Existing application deployments, DNS and data are outside this repository's authority.

## URL contract

- Marketing navigation and assets use root-relative paths. The release packager pins assets to `/releases/<id>/...` so older documents retain matching assets.
- WordPress theme 0.2.0 and later use `/` for both logo links. The header wordmark, full footer logo and theme stylesheet must ship under the same release as the HTML. Verify `wp-content/themes/myexit/assets/myexit-wordmark.svg`, `assets/myexit-logo.svg` and the theme root `style.css` in the packaged theme. Verified in the [December 21 private DEV deployment](evidence.md#hosted-branding-rollout).
- The homepage planning FAQ and shared footer link to `/privacy/`. The policy links home and to `/guides/`. The footer also links to the guides index. The website policy covers marketing only. An app privacy link requires an approved destination. Public-facing wording does not change DEV access, robots or app routing.
- On normal published pages the canonical and Open Graph URL use the public path on `https://myexit.com`. The theme’s 404 output omits canonical and Open Graph metadata so a missing URL cannot claim the homepage identity. Preserve HTTP 404 at the edge.
- Application navigation uses exactly `/go/app` (the router also accepts `/go/app/`). Start my valuation links in the header, hero, closing section, footer and understanding-value guide use normal same-tab links with `rel=noreferrer`. The educational planner remains accessible through the homepage journey cards.
- The December 8 owner follow-up supersedes the discovery recommendation to hide unavailable store links: both store labels are visible as native disabled buttons, without destinations or handlers. The homepage `/#get-app` anchor is navigation to that explanatory section, not a store redirect. No store URL, analytics or production destination is activated. See [delivery evidence](visitor-journeys-delivery.md).
- DEV CloudFront checks the owner credential, approved Host, method and path before returning **302**, `Cache-Control: no-store`, `Referrer-Policy: no-referrer` and the fixed DEV application Location. GET/HEAD only; query parameters are discarded. Unknown `/go/` routes return 404. No open redirect, path forwarding or query-driven environment selection exists. Do not add fragments or tracking parameters to app links.
- CMS preview uses the same paths but hands off to the protected DEV route. Simply Static excludes `/go` from crawling so it never exports an application page or a redirect stub. A page cannot claim the reserved namespace. The release validator permits only exact `/go/app` anchors, still rejects missing local files, and rejects hardcoded MyExit application origins in export text.
- Canonical, sitemap and Open Graph URLs are separate metadata: the theme currently uses `https://myexit.com`. Do not replace them with `/go/app` or blanket-rewrite every absolute URL. External links remain their explicitly reviewed destinations.
- APIs, OAuth callbacks and other future services require explicit environment configuration and receiver-side allowlists. A marketing app link does not change app authentication or callback registrations.

Implementation: `infra/dev/viewer-request.js.tftpl`, `wordpress/theme/header.php`, `wordpress/theme/footer.php`, `wordpress/mu-plugins/myexit-publishing.php`, `scripts/release.py`. CloudFront's live function is updated separately from content; OpenTofu ignores function code changes to preserve the selected release. The DEV publisher changes only `activeRelease`, preserving routing and the auth digest. Verify any router rollout against the deployed function and preserve its selected release/credential. Template changes alone are not a deployment.

References: [CloudFront fixed redirect example](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/functions-tutorial.html), [Simply Static exclusions](https://docs.simplystatic.com/article/112-how-to-exclude-content-from-simply-static), [URL formats and absolute metadata](https://docs.simplystatic.com/article/97-how-to-replace-urls). The custom theme handles absolute metadata while enabling root-relative navigation.

## Future promotion contract — not implemented

1. **Define the destination.** After explicit authorization, create a separate private site bucket, CloudFront/OAC, certificate, deployment role and protected GitHub environment. Verify DNS/app origin, access policy, indexing, optional service endpoints and cost. Keep roles/account guards narrow; no CMS credentials in static output.
2. **Version the environment configuration.** Record environment ID, marketing origin, fixed `/go/app` target, router version/digest, access/indexing/header policies, optional public API/analytics settings, and a configuration digest. Secrets stay outside that public record. An unknown environment or missing mapping fails closed.
3. **Prepare production-capable content before review.** Current exports embed noindex meta and a disallow-all `robots.txt`; they cannot be promoted unchanged to an indexable site. Future implementation must make the shared artifact's metadata/robots suitable for its intended public release *before* it is tested and frozen. Keep DEV protected and send DEV-only noindex response headers. Inspect SEO, sitemap, absolute social URLs, copy/privacy and any optional tracking. Do not remove noindex by changing approved bytes during promotion.
4. **Freeze and test on DEV.** Export once, validate and store the manifest/archive under an immutable release ID. Bind evidence to its SHA-256 digest and the tested configuration. Test content, links, accessibility, export failures and environment-specific routing. Later CMS edits cannot change these frozen files.
5. **Approve an exact release/configuration pair.** Record approver, timestamp, source revision, release ID, manifest digest, target environment and configuration digest. A new DEV release invalidates outstanding approval under the existing plan. Require re-review for a changed target/configuration. Checks alone do not constitute production approval.
6. **Promote without rebuilding.** A separate environment-bound Actions/OIDC job fetches the reviewed artifact, re-verifies checksums and approval under concurrency control, uploads the same bytes to immutable target paths, then activates the reviewed release/configuration pair. It must not re-export from WordPress, read whichever content happens to be newest, or search-and-replace domains in the approved artifact.
7. **Verify and record.** Check actual target hostname/TLS, content, `/go/app`, access restrictions, indexing and origin protections. Record release/config digests, actor, workflow run, previous pair and outcome. On failure, restore the previous verified pair; retain its files for rollback. New environments follow the same contract with explicit mappings, not copied PROD defaults.

For now there is no production publish button, approval registry or promotion workflow. The existing DEV publisher records release/manifest/source/previous-release evidence, but full environment configuration binding and production approval enforcement are future work. Do not equate this document with implemented functionality.

## Every-task check

`AGENTS.md` requires a URL-impact classification on every task. When affected, use the versioned [environment URL skill](../.agents/skills/myexit-environment-urls/SKILL.md), inspect this contract and the implementation, and update both evidence and durable knowledge. The same skill is installed in the owner's local Codex skills directory for reuse. Keep that installed copy aligned with the versioned source when updating the skill.
