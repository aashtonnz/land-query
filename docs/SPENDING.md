# Spending log (D-28, D-31)

Since 13 Dec 2026 (D-31) the project is back under the owner's accounts (`aashtonnz/land-query` and `aashtonnz/land-query-data`). Never link billing, enable a paid service, or create or resize a paid resource without first stating the estimated recurring cost and getting the owner's approval (Task board v1.14). Before anything that could cost money, record the estimate here and then the actual cost.

Free right now:
- **GitHub Actions on `aashtonnz/land-query`: $0.** The repository is public, and a 32-minute run on 21 Nov was billed 0 minutes.
- **Cloudflare Workers static assets (current map data / free MCP): $0** within the free allowance (currently still on Sid's account until migrated under T-140).

| Week (Mon) | Date | What | Service | Estimate | Actual | Running total for the week |
| --- | --- | --- | --- | ---: | ---: | ---: |
| 2026-11-16 | 21 Nov | Map site rebuild and R2 upload (up to about 107,000 writes of the free million) | GitHub, R2 | $0 | $0 (GitHub: 0 billable minutes, two runs; R2 refused: not enabled on the account, nothing written) | $0 |
| 2026-11-16 | 22 Nov | National rebuild, fresh download with zoning and hazards (45 jobs, 1 h 41 min; not published) | GitHub | $0 | $0 (0 billable minutes) | $0 |
| 2026-11-30 | 3 Dec | Full national map data (about 14,000 files, 2.2 GB) as Cloudflare Workers static assets on Sid's free account (no card; static asset requests free and unlimited; 20,000 files a version). B2 not used: a public bucket needs a card and B2's free daily downloads are shared with the laptop backup | Cloudflare | $0 | $0 (deployed 3 Dec, build 467d9082cd12ce6d, 14,198 files, 2.2 GB; no card on the account) | $0 |
| 2026-12-07 | 13 Dec | Owner-approved GCP Cloud Run (`us-west1`, 1 vCPU / 2 GiB, scale-to-zero, hard cap `max_instances = 2`) + Artifact Registry (pruned to 3 tags) + private GCS bucket (`land-query-data-aashtonnz-personal-prod`) via `aashtonnz/infrastructure` (T-126, I-28/I-29) | Google Cloud | ~NZ$0–$2/mo (NZ$0 one-off; Tier 1 Always Free quota) | Tracked live in Infra Overview (`app = "land-query"`) | ~NZ$0–$2/mo |
