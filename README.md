# MyExit marketing

A MyExit-themed marketing website in its own repository, with an owner-private design preview and a documented path to the requested AWS/WordPress platform.

WordPress and Simply Static publish to owner-restricted DEV through private S3 and GitHub Actions. The guides and policies are [active on production CloudFront](docs/evidence.md#production-activation-before-dns-cutover) with valuation links disabled. [www.myexit.com](https://www.myexit.com/) now serves the public site. GoDaddy forwards the root homepage to www. Share page links using www. No paid plugin, analytics or contact capture is enabled.

**DEV:** [dev.myexit.com](https://dev.myexit.com/) requires the owner's separate review credentials. **CMS:** [cms.myexit.com](https://cms.myexit.com/) has valid HTTPS and redirects to the identity sign-in page; the sole owner's Cognito/TOTP access is active and verified through a fresh browser sign-in. WordPress uses a separate owner login after that gateway.

The [implementation record](docs/wordpress-setup-record.md) is the current source of truth for resources, acceptance evidence, remaining work and future production scope. The [original audit/plan](docs/wordpress-simply-static-plan.md) preserves the starting point. The original [private Sites design preview](https://myexit-marketing-preview.yummy-kite-5393.chatgpt.site) remains available independently.

## Local development

Requires Node.js 22 or newer. There are no package dependencies to install.

```sh
npm start       # http://127.0.0.1:4317
npm run check   # links, assets, metadata, export boundary, size and syntax
npm run build   # copy the checked static source into dist/
```

Edit `site/` and reload the browser. `dist/` is generated and ignored by Git. The Sites identity is tracked in `.openai/hosting.json`; reuse it for future preview updates.

## Intended domains

| Domain | Purpose | Status |
| --- | --- | --- |
| `myexit.com` | GoDaddy permanent forward to `https://www.myexit.com` | Homepage redirect verified during propagation |
| `www.myexit.com` | Public production marketing | Live, public DNS and HTTPS verified |
| `dev.myexit.com` | Restricted marketing verification | CloudFront/private S3 provisioned; owner gate |
| `cms.myexit.com` | Private WordPress authoring | WordPress installed; DNS/HTTPS and sole-owner MFA gateway verified |
| `app.dev.myexit.com` | Existing development application | Separate project, unchanged |
| `app.myexit.com` | Production application | Separate project, unchanged |

On December 21, 2026 the owner selected www for the public website. GoDaddy stays authoritative. Existing email, application and delegated zones remain unchanged.

## WordPress development

Use Docker and a private `wordpress/.env.local` based on `.env.example`; never commit real credentials. `bash scripts/cms.sh up -d --build db wordpress` runs the isolated CMS on `http://localhost:8087`. The local database is separate from the MyExit application. Read [operations](docs/operations.md) before installation, export, backup or infrastructure changes.

`site/` is the original visual reference. Live content belongs in WordPress. The idempotent bootstrap seeds missing pages and preserves existing edits; it does not continuously synchronize the visual reference over CMS content.

The DEV site now uses **Start my valuation** links through `/go/app` to valuation step 1. Apple and Google store buttons are visible but disabled, as requested, until a separately approved activation. The homepage Shortcode block `[myexit_store_buttons]` and shared footer use the same renderer. See [visitor-journey delivery and verification](docs/visitor-journeys-delivery.md).

## Project knowledge

- [Production launch checklist](docs/production-launch-checklist.md)
- [Environment URLs and future content promotion](docs/environments-and-promotion.md)
- [Current CMS/DEV implementation and future work](docs/wordpress-setup-record.md)
- [Readiness and decisions](docs/readiness.md)
- [Current WordPress + Simply Static status and DEV plan](docs/wordpress-simply-static-plan.md)
- [Architecture, inventory and security](docs/architecture.md)
- [Costs and plugin comparison](docs/costs-and-plugins.md)
- [Implementation phases and full brief acceptance](docs/implementation-plan.md)
- [Preview operations and future publishing workflow](docs/operations.md)
- [Verification evidence](docs/evidence.md)

The owner authorized the current CMS/DEV implementation with WordPress + Simply Static Free. Full authoring, recovery and production acceptance remain open in the implementation record. Production, additional environments, paid plugins, analytics and marketing APIs require separate scope; none are activated by the future promotion design.
