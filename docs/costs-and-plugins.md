# Cost model and plugin evaluation

Verified rate sources: December 3, 2026. USD, US East (N. Virginia), 730 hours/month; US CDN traffic. This is a costed core proposal, **not a complete approved quote**: the CMS/DEV identity-access service remains unselected. That initial proposal did not provision resources. The later owner-authorized CMS/DEV resources below are now chargeable; no paid software license was purchased.

December 7 follow-up decision: **Simply Static Free + our own GitHub Actions deployment is selected**, with $0 exporter licensing. Pro and Staatic remain comparison history only. The [current DEV plan](wordpress-simply-static-plan.md) led to the refreshed one-CMS/one-DEV allowance below. The model below includes two distributions. The old static-only DEV estimate omits CMS and cannot represent this stack. Simply Static capabilities and CLI requirements were rechecked December 7; AWS rates below retain their December 3 verification date.

## Current owner-only CMS + DEV allowance — December 7

The owner authorized the lowest practical self-hosted CMS/DEV setup. Applied: one t4g.small at $0.0168/hour (AWS Price List API checked December 7), 20 GB gp3, one IPv4, private S3 artifacts/backups, one CloudFront distribution, Cognito Lite and standard public-repository Actions runners. No RDS, ALB, NAT gateway, WAF, paid theme, Pro exporter or production distribution.

| Component | Low-traffic planning basis | Monthly USD |
| --- | --- | ---: |
| EC2 | $0.0168 × 730 hours; standard CPU credits, no surplus-credit mode | 12.26 |
| gp3 | 20 GB × $0.08 | 1.60 |
| IPv4 | One attached address, $0.005 × 730 hours | 3.65 |
| Core subtotal | Before variable storage/traffic and tax | 17.51 |
| Modest backups, requests and traffic allowance | Usage dependent; not a hard cap | about 2.50–7.50 |
| **Planning total** | **Sole owner, light DEV use** | **about 20–25** |
| WordPress, MariaDB, Simply Static Free, custom theme | No purchased software license | 0 |
| Cognito Lite | One direct user, within current organization-wide free allowance | 0 assumed |
| GitHub standard Actions runners | Public repository; private exports stay in S3 | 0 |

[EC2 rates](https://aws.amazon.com/ec2/pricing/on-demand/), [Cognito pricing](https://aws.amazon.com/cognito/pricing/), [GitHub billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions). Disk/IPv4 rates retain the December 3 API verification below. Actual billing has not yet accumulated; this is an estimate, not an invoice or cap. No email/SNS notification subscription was created. Daily backup/30-day retention is configured; restore and monitoring evidence is tracked separately.

Stopping EC2 saves compute while stopped but EBS, the retained IPv4, S3 and any CDN usage still cost money. Root EBS is intentionally retained on termination; cleanup requires an explicit retention decision. Never destroy the volume to reduce cost without a verified restorable backup.

## Historical full-platform model (not the deployed DEV bill)

The following December 3 model includes a larger x86 host, two distributions and WAF. It is preserved for future production comparison and must not be added to the current DEV estimate.

### Fixed/core assumptions

| Component | Basis | Monthly USD |
| --- | --- | ---: |
| EC2 WordPress + local MariaDB | t3.small Linux, $0.0208/hour × 730; AWS Price List API verified | 15.18 |
| Database license/service | Local MariaDB, included in host; no RDS | 0.00 |
| Encrypted gp3 disk | 30 GB × $0.08/GB-month; Price List API verified | 2.40 |
| Public IPv4 for outbound connectivity | $0.005/hour × 730; Price List API verified; no inbound CMS exposure | 3.65 |
| Snapshot allowance | 60 GB retained incremental blocks × $0.05/GB-month; validate actual churn | 3.00 |
| Static releases, DB/file backups | 10 GB S3 Standard × $0.023/GB-month; Price List API verified | 0.23 |
| S3 uploads | 2,000 PUTs at $0.005/1,000 | 0.01 |
| WAF for two distributions | $0.01/protected-resource-hour × 730 × 2 | 14.60 |
| DNS | Existing zones/GoDaddy retained; no incremental zone assumed | 0.00 |
| ACM | Standard non-exported public CloudFront certificate | 0.00 |
| GitHub Actions | Public repository, standard hosted runner only; no larger runners | 0.00 |
| **Core before traffic/monitoring/access** | Rounded displayed values | **39.07** |

Sources: [EC2 pricing](https://aws.amazon.com/ec2/pricing/on-demand/), [EBS pricing](https://aws.amazon.com/ebs/pricing/), [VPC pricing](https://aws.amazon.com/vpc/pricing/), [S3 pricing](https://aws.amazon.com/s3/pricing/), [WAF pricing](https://aws.amazon.com/waf/pricing/), [ACM pricing](https://aws.amazon.com/certificate-manager/pricing/), [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions). EC2/S3/gp3/IPv4 rates were also queried directly through `aws pricing get-products` with the marketing profile; no resources were changed.

## Traffic scenarios

Model a future content-heavy site at 1 MB/page view and 25 requests/view, 80% CDN cache hits. These are explicit planning assumptions, not measured preview performance. The current preview is much smaller. Requests/bytes include expected DEV traffic within the scenario. Ignore free-tier credits conservatively; actual invoice may be lower. No volume-discount or unlimited-traffic claim.

CloudFront US pay-as-you-go: $0.085/GB and $0.01/10,000 HTTPS requests. WAF base request fee: $0.60/million. S3 GET: $0.0004/1,000 origin requests. Monitoring is an allowance, not a verified service quote; refine log volume, retention and alarms in the resource plan.

| Monthly measure | Low | Medium | High |
| --- | ---: | ---: | ---: |
| Page views | 10,000 | 100,000 | 1,000,000 |
| CDN transfer | 10 GB | 100 GB | 1,000 GB |
| CDN requests | 250,000 | 2,500,000 | 25,000,000 |
| Core above | $39.07 | $39.07 | $39.07 |
| CloudFront bytes + requests | $1.10 | $11.00 | $110.00 |
| WAF requests | $0.15 | $1.50 | $15.00 |
| S3 GET requests | $0.02 | $0.20 | $2.00 |
| Monitoring allowance | $2.00 | $5.00 | $15.00 |
| **Costed core total** | **$42.34** | **$56.77** | **$181.07** |
| Selected Simply Static Free license | $0.00 | $0.00 | $0.00 |
| CMS/DEV access service | Quote pending | Quote pending | Quote pending |

Source: [CloudFront pay-as-you-go](https://aws.amazon.com/cloudfront/pricing/pay-as-you-go/). CloudFront also advertises flat-rate plans, including Free and $15/month Pro per distribution, with bundled services. Compare eligibility, request/transfer allowances and required access/edge features before choosing; do not add standalone WAF costs again if included. [CloudFront plans](https://aws.amazon.com/cloudfront/pricing/).

Excluded, to price before enabling: tax, support, domain renewals, cross-region backup transfer/storage, customer-managed KMS keys, additional DNS zones/queries, CPU surplus credits, excess EBS IOPS/throughput, outbound CMS data, excess invalidations and identity-provider/tunnel charges. Snapshot and S3 retention assumptions must be tested. The high scenario may need a different CDN plan; compare at approval time.

Optional API Gateway, Lambda, DynamoDB, SES and Secrets Manager are **disabled ($0 incremental)** in this design phase. Their future usage, retention, email recipients and security controls are not defined, so no invented API budget is included. Price an explicit workload before approving that phase.

## Hosting alternatives

Lightsail's published 2 GB/60 GB Linux plan is $12/month and snapshot storage is $0.05/GB-month. It can lower CMS cost, but verify the region/bundle, private access, export automation and credential model before selection. No trial credits are assumed. A separate managed database is unnecessary initially and adds recurring cost. [Lightsail rates](https://aws.amazon.com/lightsail/pricing/).

## Exporter/license comparison

| Candidate | Verified capability / recurring license | Decision |
| --- | --- | --- |
| Simply Static Free | ZIP/local-directory export; free. WordPress directory showed 3.9.2 in the initial audit; WP-CLI/advanced deployment is described as Pro | Selected: 3.9.3 installed; free export verified. End-to-end Actions evidence is tracked in the setup record |
| Simply Static Pro | $99/year for one WordPress site; annual renewal covers updates/support; S3/GitHub deployment, automation/WP-CLI | Historical comparison only; not selected or purchased |
| Staatic Community | Directory showed 1.15.2; free core lists local/S3/GitHub/ZIP deployment, publication UI and WP-CLI | Historical alternative; superseded by owner's December 7 Simply Static selection |
| Staatic Premium | Adds forms/search/scheduling/change-based publication; a current self-hosted price was not verified | Not selected; no price or license suitability assumed |

Sources: [Simply Static directory](https://wordpress.org/plugins/simply-static/), [Simply Static pricing](https://simplystatic.com/pricing/), [Staatic directory](https://wordpress.org/plugins/staatic/), [Staatic pricing](https://staatic.com/pricing/). Directory version/maintenance metadata is an observation, not a security clearance. Published websites remain static if an exporter subscription lapses, but update/support/renewal and continued installed-feature behavior must be checked in the actual license before buying.

Use Simply Static Free as the single exporter. The vendor's [WP-CLI documentation](https://docs.simplystatic.com/article/51-working-with-wp-cli) requires Pro; our plan does not use that interface. Export to a dedicated local staging directory, then use our own completion adapter, private artifact handoff and GitHub Actions validation/deployment. Prove completion/failure handling against the pinned free plugin version. Use relative exported asset paths and a local authenticated crawl; prove private-origin compatibility, deletes, redirects, sitemap, navigation and unsupported dynamic behavior using the selected WordPress/theme versions. Keep the release approval system independent of exporter credentials.

GitHub documents standard hosted runner execution in public repositories as free; larger runners and storage follow separate billing rules. Use a standard Linux runner and private S3 release storage. This removes the Pro license expense, not AWS infrastructure costs or the maintenance work for our integration. [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

Gutenberg/core themes can supply the initial editing surface without buying a builder. For SEO, evaluate **one** of Yoast or Rank Math; free editions are candidates, not yet approved/installed. Prefer an AWS-role-based backup job to adding overlapping backup plugins. Evaluate a maintained MFA integration; avoid installing Wordfence and other overlapping security stacks without a defined requirement. UpdraftPlus is an alternative, not an automatic dependency. Exact versions, licenses, advisories, renewal terms and compatibility for these secondary candidates remain a pre-installation gate.

One-time paid-theme licenses: $0 selected; use our own Gutenberg theme/patterns. Recurring exporter license: $0 with Simply Static Free. Other plugin choices must retain the free-first requirement and prove compatibility. Purchased themes, external access subscriptions, and any additional paid plugins require explicit owner approval. Do not present this preliminary comparison as a completed vulnerability audit.
