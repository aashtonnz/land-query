# Tasks

Last updated: 2026-12-13 (Pacific/Auckland)
Follows: task board v1.14 (ai-working-practices), changelog to entry 44

Standing priorities:
- Costs (D-28, D-31): never link billing, enable a paid service, or create or resize a paid resource without first stating the estimated recurring cost and getting the owner's approval; log estimates and actuals in [`docs/SPENDING.md`](docs/SPENDING.md).
- Do not contact external people or organisations.
- Keep what exists clearly distinct from what is planned (D-12).
- Risk list: [`RISKS.md`](RISKS.md) | Decision log: [`DECISIONS.md`](DECISIONS.md) | Plan details: [`PLAN.md`](PLAN.md) | Sources: [`SOURCES.md`](SOURCES.md) | Done archive: [`TASKS-archive.md`](TASKS-archive.md)

## Doing (at most 3)

## Waiting on you
- T-140: Choose the map/site domain and migrate Cloudflare Workers + GitHub secrets off Sid's accounts (D-31). Suggested: point GitHub Pages to `aashtonnz.github.io/land-query` or your own domain, move map/free-MCP Workers to your Cloudflare account, and confirm `LINZ_API_KEY`, `STATSNZ_API_KEY`, and `DATA_DEPLOY_KEY` on `aashtonnz/land-query`. Raised 2026-12-13.
- T-126: Approve hosting for the full query and CSV export service so outside agents can use it ([proposal](docs/proposals/2026-11-16-hosted-service.md)). Suggested: GCP Cloud Run via `aashtonnz/infrastructure` (`modules/cloud-run-gcp/`, 2 GB, scale-to-zero ~NZ$0–$2/mo at low traffic) rather than Fly.io (~US$12/mo). Raised 2026-11-16.
- T-35: Send the drafted licence-confirmation emails to Auckland, Wellington City, KCDC, and GWRC ([drafts](docs/drafts/2026-11-18-council-licence-requests.md)); Auckland zoning (23% of NZ parcels) is the biggest gain. Raised 2026-11-06.
- T-83: Run the next full Kāpiti rebuild (free on GitHub Actions) to publish the `unmapped_structure_m2` LiDAR warning column (D-19) when ready to batch it. Raised 2026-11-09.

## Next (in order, at most about 10)
- T-141: Replace legacy Sid-laptop publish/refresh scripts (`service/laptop/`, `site/publish_full.sh`, `site/walk_refresh.sh`) with GitHub Actions or owner-run workflows (D-31). Not started; see [`PLAN.md`](PLAN.md).
- T-136: First paying customer — consents layer ("Shovels for NZ") plus scoped district/region search and CSV export with sidecar. Prototype consents matcher and step-2 search/export merged 5 Dec ([`REPORT.md`](REPORT.md)); next: time on real national results, test one real council consents list, and confirm export caps, payment route, and outreach with owner.
- T-131: Confirm remaining demand deep-dive licences ([licences.md](docs/research/demand-2026-12-03/licences.md)). Most confirmed CC BY 4.0; next: confirm Education Counts (schools/equity index) and Treaty RFR land.
- T-132: Area ladder (meshblock → NZ) and NZDep2023. Built and live on the map with review fixes merged 5 Dec ([review](docs/reviews/2026-12-04-area-ladder-review.md)); next: deploy prepared area files to the query service and get owner sign-off on review findings 6, 8, and 9.
- T-133: National zoning in one schema ([scope](docs/proposals/2026-12-03-national-zoning-scope.md)). 7 more councils added in code for the 3 Jan national build; next: verify 3 Jan build and resolve the 6 remaining councils (Selwyn, Waikato, Timaru, Mackenzie, Kaikōura, Waimate).
- T-134: National hazards coverage (tsunami, liquefaction, flood, coast, faults). Tsunami (4 regions) and liquefaction (Tasman, Auckland, Christchurch) wired into code; next: run first live fetches, schedule monthly refresh (`T-141`), and deploy.
- T-135: Walking distances on OpenStreetMap (ODbL). Live on the map and released (`walking-2026-12-01`), refresh script built; next: wire into deployed query service, replace laptop refresh timer (`T-141`), and add school zones/equity index after `T-131`.
- T-139: Other top-10 layers (DOC conservation land, DOC tracks, Stats NZ jobs/dwellings, LCDB v6, Police crime, Māori land/RFR). Conservation land, open DOC tracks, and Stats NZ business/dwellings built on fixtures; next: run first live fetches/builds and publish (`T-141`).

## Planned (after Next, by phase)
Release & polish:
- T-138: Publish `site/terms.html` live once the site domain is settled (`T-140`), and update liability terms before charging (`T-136`).
- T-137: Country-wide condition search, parcel change alerts, and bulk screening once `T-132`–`T-135` are live.
- T-110: Measure at the next council rebuild whether Kāpiti/Porirua builds should empty sun and view values near a survey edge.

## Later / ideas
- T-26: Put the free Cloudflare Workers MCP (`/mcp`) behind a WAF rate-limiting rule before public announcement (packed to ~5,850 files, ~10 ms CPU on 5 Dec; [`service/free/REPORT.md`](service/free/REPORT.md)).
- T-27: Australia expansion, one state at a time (NSW first), after NZ's national index and top-10 layers are solid and monthly-refreshed; see [`PLAN.md`](PLAN.md).
- Wind exposure model that accounts for open sea and prevailing westerlies (earlier height class failed against KCDC zones).
- T-18, T-19: Statutory PDF parser test and accuracy gate (deferred with consents and plan text, D-12).
- T-20: Sentinel-1/2 as labelled area context (not parcel facts).
- Deferred domains (one task each when picked up): plan rule text, issued consents, power and fibre, geotech (NZGD, S-map), current valuations, historic aerials, groundwater and water takes, LUC, Māori land (Pātaka Whenua terms), parcel lineage, census and schools, traffic counts; sale prices and building interiors once a lawful source exists.
- Deferred measures needing data we lack: road noise, driveway swept paths, CPT-based liquefaction, stereo fill reconstruction.
- GNS strong-motion and GeoNet shake-map ingestion after M4.5+ earthquakes.

## Done (last two weeks, newest first)
- Return to `aashtonnz` accounts and sync working practices to entry 44: updated 12 code/workflow/site/test files from `sidnetski-org` to `aashtonnz`, recorded D-31, updated `AGENTS.md`/`STYLE.md`/`README.md`/`SPENDING.md`, moved open-task detail to `PLAN.md`, and archived Done items older than two weeks to [`TASKS-archive.md`](TASKS-archive.md). 2026-12-13.
- T-129, T-127: Closed by the move to Sid (D-29; subsequently superseded by D-31). 2026-12-02.

Retired: T-22 (replaced by QA checks in T-21), T-23 (replaced by T-36), T-130 (handover to Sid superseded by D-31; remaining return work split into T-140 and T-141). Dropped: valuation objection letter generator (built on dropped domains).
