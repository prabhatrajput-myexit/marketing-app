# Marketing repository

Read docs/readiness.md and docs/architecture.md before edits. Keep this marketing project independent of the MyExit application and its native clients. Preserve unrelated work.

The owner authorized the low-cost, sole-owner WordPress and DEV implementation on December 7, 2026. Read docs/wordpress-setup-record.md for current evidence and open gates. Keep production, app resources, paid licenses, new users and data collection outside this authorization. Never label planned or unverified components as implemented.

Use MyExit blue (#2563eb), truthful product copy, semantic HTML and accessible controls. No fabricated customers, testimonials, performance results or valuation estimates. Any educational example must be labeled illustrative.

Run npm run check and npm run build, inspect the changed flows in a browser, update docs/evidence.md and record actual limits. Do not confuse responsive-browser tests with native device tests. Keep credentials, private customer information and raw cloud state out of this public repository.

## Environment URLs on every task

Before edits, record whether the task affects URLs, navigation, redirects, assets, APIs, authentication callbacks, SEO/social metadata, export or deployment. If none apply, record `URL impact: none` with a brief reason. Otherwise read and apply [myexit-environment-urls](.agents/skills/myexit-environment-urls/SKILL.md) and the current [environment and promotion contract](docs/environments-and-promotion.md).

Keep content links portable: internal pages/assets use relative paths; app navigation uses `/go/app`. Environment-specific destinations belong in explicit, validated routing/configuration. Never infer a new environment's domain, fall back to production, accept arbitrary redirect targets, or deploy outside the owner's authorized environments. Keep absolute canonical/social URLs distinct from navigation URLs. Verify affected links and access controls in each authorized environment; label unimplemented environments as planned. Update the environment contract and acceptance evidence in the same change when behavior changes.
