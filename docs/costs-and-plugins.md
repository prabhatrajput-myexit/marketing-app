# Cost model and plugin evaluation

Verified rate sources: December 3, 2026. USD, US East (N. Virginia), 730 hours/month; US CDN traffic. This is a costed core proposal, **not a complete approved quote**: the CMS/DEV identity-access service remains unselected. No paid resources or licenses have been provisioned or purchased.

## Fixed/core assumptions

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
| Optional Simply Static Pro, amortized | +$8.25 | +$8.25 | +$8.25 |
| CMS/DEV access service | Quote pending | Quote pending | Quote pending |

Source: [CloudFront pay-as-you-go](https://aws.amazon.com/cloudfront/pricing/pay-as-you-go/). CloudFront also advertises flat-rate plans, including Free and $15/month Pro per distribution, with bundled services. Compare eligibility, request/transfer allowances and required access/edge features before choosing; do not add standalone WAF costs again if included. [CloudFront plans](https://aws.amazon.com/cloudfront/pricing/).

Excluded, to price before enabling: tax, support, domain renewals, cross-region backup transfer/storage, customer-managed KMS keys, additional DNS zones/queries, CPU surplus credits, excess EBS IOPS/throughput, outbound CMS data, excess invalidations and identity-provider/tunnel charges. Snapshot and S3 retention assumptions must be tested. The high scenario may need a different CDN plan; compare at approval time.

Optional API Gateway, Lambda, DynamoDB, SES and Secrets Manager are **disabled ($0 incremental)** in this design phase. Their future usage, retention, email recipients and security controls are not defined, so no invented API budget is included. Price an explicit workload before approving that phase.

## Hosting alternatives

Lightsail's published 2 GB/60 GB Linux plan is $12/month and snapshot storage is $0.05/GB-month. It can lower CMS cost, but verify the region/bundle, private access, export automation and credential model before selection. No trial credits are assumed. A separate managed database is unnecessary initially and adds recurring cost. [Lightsail rates](https://aws.amazon.com/lightsail/pricing/).

## Exporter/license comparison

| Candidate | Verified capability / recurring license | Decision |
| --- | --- | --- |
| Simply Static Free | ZIP/local-directory export; free. WordPress directory showed 3.9.2, recently updated; WP-CLI/advanced deployment is described as Pro | Viable for manual export or a narrowly reviewed adapter; prove automation instead of assuming it |
| Simply Static Pro | $99/year for one WordPress site; annual renewal covers updates/support; S3/GitHub deployment, automation/WP-CLI | Optional after proof that the free path fails requirements; no purchase made |
| Staatic Community | Directory showed 1.15.2; free core lists local/S3/GitHub/ZIP deployment, publication UI and WP-CLI | First proof-of-concept candidate for a free automated exporter |
| Staatic Premium | Adds forms/search/scheduling/change-based publication; a current self-hosted price was not verified | Not selected; no price or license suitability assumed |

Sources: [Simply Static directory](https://wordpress.org/plugins/simply-static/), [Simply Static pricing](https://simplystatic.com/pricing/), [Staatic directory](https://wordpress.org/plugins/staatic/), [Staatic pricing](https://staatic.com/pricing/). Directory version/maintenance metadata is an observation, not a security clearance. Published websites remain static if an exporter subscription lapses, but update/support/renewal and continued installed-feature behavior must be checked in the actual license before buying.

Choose only one exporter. Use relative exported asset paths and a local authenticated crawl; prove private-origin compatibility, deletes, redirects, sitemap, navigation and unsupported dynamic behavior using the selected WordPress/theme versions. Keep the release approval system independent of exporter credentials.

Gutenberg/core themes can supply the initial editing surface without buying a builder. For SEO, evaluate **one** of Yoast or Rank Math; free editions are candidates, not yet approved/installed. Prefer an AWS-role-based backup job to adding overlapping backup plugins. Evaluate a maintained MFA integration; avoid installing Wordfence and other overlapping security stacks without a defined requirement. UpdraftPlus is an alternative, not an automatic dependency. Exact versions, licenses, advisories, renewal terms and compatibility for these secondary candidates remain a pre-installation gate.

One-time paid-theme licenses: $0 selected; price/license unknown until a theme is chosen. Recurring paid-plugin licenses: $0 committed; $99/year optional exporter. Purchased themes, external access subscriptions, and any additional plugins require explicit owner approval. Do not present this preliminary comparison as a completed vulnerability audit.
