# MyExit marketing

A MyExit-themed marketing website in its own repository, with an owner-private design preview and a documented path to the requested AWS/WordPress platform.

**Current scope:** static HTML, CSS and JavaScript. Homepage, planning guide, three educational resource pages, FAQs, privacy notice and 404 page. No framework, tracking, data capture, database or application credentials. This is not yet a WordPress theme or production publishing system.

**Live owner-private preview:** [Open MyExit](https://myexit-marketing-preview.yummy-kite-5393.chatgpt.site)

[Deployment and CI evidence](docs/release.md).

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
| `myexit.com` | Public production marketing | Not deployed by this project |
| `www.myexit.com` | Redirect to production marketing | Not configured |
| `dev.myexit.com` | Restricted marketing verification | Planned; preserve the existing DEV DNS zone |
| `cms.myexit.com` | Private WordPress authoring | Not provisioned |
| `app.dev.myexit.com` | Existing development application | Separate project, unchanged |
| `app.myexit.com` | Production application | Separate project, unchanged |

The owner confirmed this split on December 3, 2026. Marketing can use the DEV zone apex while the application uses its `app` record. No delegation replacement is required.

## Project knowledge

- [Readiness and decisions](docs/readiness.md)
- [Architecture, inventory and security](docs/architecture.md)
- [Costs and plugin comparison](docs/costs-and-plugins.md)
- [Implementation phases and full brief acceptance](docs/implementation-plan.md)
- [Preview operations and future publishing workflow](docs/operations.md)
- [Verification evidence](docs/evidence.md)

The AWS architecture is a proposal awaiting approval. The brief's full acceptance criteria remain open. No AWS workload, production DNS record, paid plugin, or marketing API was created as part of this preview.
