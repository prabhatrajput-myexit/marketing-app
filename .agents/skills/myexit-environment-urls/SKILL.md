---
name: myexit-environment-urls
description: Review environment-dependent URLs in MyExit marketing features, content, redirects, authentication, export and deployment changes. Keep links portable across DEV and future environments while preserving deployment scope.
---

# MyExit environment URLs

At task readiness, identify affected URL behavior or record why URL impact is none. For marketing-app, read `AGENTS.md` and `docs/environments-and-promotion.md` from the repository root; they own the current environment inventory. Inspect implementation and callers, not only plans. For another MyExit repository, use its own canonical environment contract instead of assuming marketing's rules apply.

Classify affected addresses:
- Same-site pages, anchors and assets: portable paths; preserve versioned assets.
- Application entry: marketing `/go/app`; the approved environment router supplies the fixed destination. Do not put app hostnames in editable content or exports.
- APIs, OAuth callbacks, email links and external services: explicit per-environment configuration and allowlists; verify the receiver and auth boundary. Never derive them by blindly replacing domain substrings.
- Canonical, sitemap and social metadata: absolute public URLs as required, handled separately from navigation. Non-production access/indexing controls must remain effective.

For each affected environment, record the marketing/source origin, destination, access, indexing, query/fragment policy and implementation status. Search code/config and canonical docs before asking about a missing target. An unknown target stays disabled; never default to PROD. The URL audit itself does not authorize provisioning, publishing or changing other environments.

For redirects, preserve auth/host/method checks, allow only intended routes and fixed destinations, and avoid forwarding credentials or arbitrary `next`/`redirect` parameters. Decide caching explicitly. Ensure export crawling excludes runtime routes and validators allow only documented virtual navigation routes; unknown local links must still fail.

Verify normal links and relevant failures: unauthorized access, wrong host, unsupported methods, unknown routes, query injection, hardcoded cross-environment destinations, export integrity, and actual browser navigation. A source edit or unit test is not a live deployment. Report exactly which environments were tested; never claim native platform verification from a browser.

Promote immutable content with a separately versioned environment routing/configuration digest. Approval must bind both, checks must precede activation, and rollback restores the pair. Do not silently rewrite approved bytes or rebuild from newer CMS content during promotion. Document indexing/configuration differences before review.

Update the owning knowledge base and acceptance evidence with implemented behavior, planned environments, actual tests and remaining gaps. Keep private URLs containing secrets, credentials and raw logs out of shared documentation.
