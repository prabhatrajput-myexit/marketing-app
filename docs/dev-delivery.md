# Historical static-only AWS DEV draft — never deployed

**Superseded December 7, 2026 by the [WordPress + Simply Static DEV plan](wordpress-simply-static-plan.md).** This interrupted draft contains no completed deployment. Its static-only scope was an incorrect interpretation of the DEV-only instruction: the owner expects WordPress authoring and Simply Static export. Retain the draft and starter infrastructure for review, but do not treat the proposed access controls or cost estimate below as deployed or approved for the CMS platform.

Original request: December 3, 2026, owner: “yes it looks good deploy on dev server for now nothing on prod.” DEV-only authorization remains valid. The subsequent WordPress correction and December 7 plan request supersede this draft's assumption that CMS could be excluded. Production remains excluded.

## Readiness

| Field | Record | Source |
| --- | --- | --- |
| Ticket | Owner's DEV-only deployment request | Chat December 3 |
| Ticket revision | December 3, 2026; exact update timestamp unavailable in chat | Owner request |
| Inspected commit | marketing 251497076dc7f8eed2a24e2352d8c026c24ec94c; infrastructure 8521d36c3a51d69035aa209d6860652cc336204d | git rev-parse HEAD |
| Who | Owner reviews the private DEV site; no other reviewer is added | Owner request and original brief DEV access rule |
| What | DEV-1 static HTTPS at dev.myexit.com; DEV-2 authenticated origin/CDN access; DEV-3 immutable artifact and rollback; DEV-4 preserve application/production; DEV-5 source/evidence in GitHub | Owner request, brief sections 9, 12, 13, 19 |
| When | Provision privately, upload immutable release, test before publishing DEV apex DNS | Deployment sequence |
| Where | New infra/dev OpenTofu root in marketing-app; marketing account workloads/state; existing DEV zone only for cert validation and apex A/AAAA | Existing infra conventions and DNS readback |
| Why | Let owner review the approved design on the requested AWS DEV hostname | Owner request |
| How | Account guards, saved plan review, static checks, edge-auth tests, live positive/negative HTTP checks, DNS/TLS readback and source push. Rollback changes active release; no destructive sync | Implementation |

## Findings and decisions

| Status | Finding | Evidence / decision | Blocking |
| --- | --- | --- | --- |
| Verified | Marketing and DEV SSO identities match their expected account IDs | STS calls, explicit profiles | No |
| Verified | Marketing account has no existing CDN/certificate/site bucket; existing state bucket and lock table are ready | Read-only CloudFront/ACM/S3/DynamoDB inventory | No |
| Verified | DEV zone has no apex A/AAAA; app/API records already exist and will be preserved | Route 53 list-resource-record-sets | No |
| Conflict | This draft excluded WordPress/CMS as well as production | Owner's correction requires WordPress + Simply Static for DEV; superseded December 7 | Yes, resolved by new plan |
| Unknown | Proposed temporary owner access used a high-entropy HTTP Basic credential, with a hash in edge configuration | Unapplied draft; not the final named-user/MFA access design | Yes, access design remains open |
| Verified | Draft publish_dns defaults to false | No DNS creation was performed; authenticated pre-DNS checks remain a proposed gate | No |

Proposed behavior only: temporary HTTP Basic access would protect every request, including assets and the CloudFront hostname. WAF, header-log exclusions, rotation and HTTPS were planned but never provisioned or tested. This would not by itself satisfy the final named-user/MFA requirement. Do not reuse the draft access design without reviewing it against the current plan.

## DEV cost estimate

For one distribution, 10 GB/month transfer, 250,000 requests, 1 GB retained S3 releases and 20% origin cache misses: WAF protected resource about $7.30/month plus $0.15 requests; CloudFront about $1.10; edge function $0.025; S3 about $0.05 including request allowance. Total **about $8.63/month**, excluding free-tier credits, taxes, excess traffic and existing state/DNS costs. No CMS compute, database, paid plugins, API or analytics are added. Source rates were verified December 3 in costs-and-plugins.md and [CloudFront Functions pricing](https://aws.amazon.com/cloudfront/pricing/pay-as-you-go/). This is a usage estimate, not a hard cap.

## Acceptance evidence

| ID | Requirement | Verification | Result |
| --- | --- | --- | --- |
| DEV-1 | Approved site served at HTTPS DEV hostname | Pending deployment/TLS/browser checks | Blocked |
| DEV-2 | Unauthenticated access denied; private origin; noindex/security headers | Pending unit and deployed positive/negative checks | Blocked |
| DEV-3 | Artifact checksum, no overwrite, full release activation and rollback | Pending release/route checks | Blocked |
| DEV-4 | Production and application resources/records preserved | Pending saved-plan and before/after DNS comparison | Blocked |
| DEV-5 | Code, verification and operations pushed to target GitHub repository | Pending push and CI | Blocked |

No native application behavior changes. Responsive web checks do not constitute Android/iOS native acceptance. Full AWS/WordPress acceptance remains separately tracked in implementation-plan.md.
