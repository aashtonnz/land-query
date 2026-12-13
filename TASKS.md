# Tasks

Last updated: 2026-12-13 (Pacific/Auckland)
Follows: task board v1.14 (ai-working-practices), changelog to entry 44

Standing priorities:
- Strategy (D-32): Launch the NZ map + queryable API/MCP free on a standalone domain with an interest/waitlist form (including Australia), review demand at 30 days, and freeze speculative NZ data layers until real users pull.
- Costs (D-28, D-31): never link billing, enable a paid service, or create or resize a paid resource without first stating the estimated recurring cost in NZD/mo and getting the owner's approval; log estimates and actuals in [`docs/SPENDING.md`](docs/SPENDING.md).
- Do not contact external people or organisations.
- Keep what exists clearly distinct from what is planned (D-12).
- Risk list: [`RISKS.md`](RISKS.md) | Decision log: [`DECISIONS.md`](DECISIONS.md) | Plan details: [`PLAN.md`](PLAN.md) | Sources: [`SOURCES.md`](SOURCES.md) | Done archive: [`TASKS-archive.md`](TASKS-archive.md)

## Doing (at most 3)

## Waiting on you
- T-140: Complete Sid disentanglement — `https://landquery.totaralabs.com` (map, docs, terms, `llms.txt`) and `https://api.landquery.totaralabs.com/mcp` live over HTTPS, `DATA_DEPLOY_KEY` rotated (both old Sid deploy keys revoked), and Sid Cloudflare references removed (2026-12-13); remaining: add `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, and `LQ_DATA_URL` to run `.github/workflows/site-publish.yml` onto your Cloudflare account, and replace `LINZ_API_KEY` / `STATSNZ_API_KEY` on `aashtonnz/land-query` & `aashtonnz/land-query-data` with your own keys before 3 Jan (D-31, D-32). Raised 2026-12-13.
- T-35: Send drafted licence-confirmation emails to Auckland, Wellington City, KCDC, and GWRC ([drafts](docs/drafts/2026-11-18-council-licence-requests.md)); optional before launch, biggest NZ zoning gain if Auckland opens up. Raised 2026-11-06.
- T-83: Run the next full Kāpiti rebuild (free on GitHub Actions) to publish the `unmapped_structure_m2` LiDAR warning column (D-19) when ready to batch it. Raised 2026-11-09.

## Next (in order, at most about 10)
- T-141: Run [`.github/workflows/site-publish.yml`](.github/workflows/site-publish.yml) once your Cloudflare credentials are added (`T-140`, dry-run verified green in 9m51s on 2026-12-13), and retire remaining legacy laptop scripts (`site/walk_refresh.sh`, `service/laptop/`). Steps 1 (`national.yml` Actions publish) & 2 (`site-publish.yml` Actions map deploy) done 2026-12-13.
- T-144: Gate — 30-day post-launch demand review (D-32): review real usage, API traffic, and waitlist/interest signups across NZ and Australia; pick the winning paid wedge (and spin up NZ Ltd + Merchant of Record) or pivot to Australia / park.
- T-138: Wire a live signup endpoint into `docs.html` (`data-endpoint`), and update liability terms before charging (`https://landquery.totaralabs.com/terms.html` & `/docs.html` live over HTTPS 2026-12-13).

## Planned (after Next, by phase)
Frozen until post-launch demand review (`T-144`, D-32) — details in [`PLAN.md`](PLAN.md):
- T-136: Commercial monetisation — paid CSV export / Pro API / consents ("Shovels for ANZ") once `T-144` picks the winning wedge ([`REPORT.md`](REPORT.md)).
- T-27: Australia expansion (NSW/VIC first) — smoke-tested via the launch waitlist (`T-142`); build if AU demand pulls or NZ demand is thin (D-32).
- T-132: Area ladder (meshblock → NZ) & NZDep2023 — deploy prepared area files to hosted service and close open review findings 6, 8, and 9.
- T-133: National zoning in one schema — verify 3 Jan build (7 newly added councils) and remaining 6 councils.
- T-134: National hazards (tsunami, liquefaction, flood, coast, faults) — live fetches and monthly refresh once needed.
- T-135: Walking distances (OSM, ODbL) — replace legacy laptop refresh script and wire into hosted query service.
- T-139: Other top-10 layers (DOC conservation land, DOC tracks, Stats NZ jobs/dwellings, LCDB v6, Police crime, Māori land/RFR) — live fetches parked until `T-144`.
- T-131: Confirm remaining demand deep-dive licences (Education Counts, Treaty RFR).
- T-137: Country-wide condition search, parcel change alerts, and bulk screening unlocks.
- T-110: Measure at the next council rebuild whether Kāpiti/Porirua builds should empty sun and view values near a survey edge.

## Later / ideas
- T-26: Put the free Cloudflare Workers MCP (`/mcp`) behind a WAF rate-limiting rule on the new domain before wide announcement ([`service/free/REPORT.md`](service/free/REPORT.md)).
- Wind exposure model that accounts for open sea and prevailing westerlies (earlier height class failed against KCDC zones).
- T-18, T-19: Statutory PDF parser test and accuracy gate (deferred with consents and plan text, D-12).
- T-20: Sentinel-1/2 as labelled area context (not parcel facts).
- Deferred domains (one task each when picked up): plan rule text, issued consents, power and fibre, geotech (NZGD, S-map), current valuations, historic aerials, groundwater and water takes, LUC, Māori land (Pātaka Whenua terms), parcel lineage, census and schools, traffic counts; sale prices and building interiors once a lawful source exists.
- Deferred measures needing data we lack: road noise, driveway swept paths, CPT-based liquefaction, stereo fill reconstruction.
- GNS strong-motion and GeoNet shake-map ingestion after M4.5+ earthquakes.

## Done (last two weeks, newest first)
- T-126 & T-143: Deployed full DuckDB + CSV export MCP API to GCP Cloud Run (`https://land-query-h7g7cdmi5q-uw.a.run.app`, `us-west1`, 1 vCPU / 2 GiB, scale-to-zero, hard cap `max_instances = 2`, ~NZ$0–$2/mo inside Always Free quota) via `aashtonnz/infrastructure` (`modules/cloud-run-gcp/`, `apps/land-query/`, `deploy-land-query.yml`), added fast GCS startup loading (`service/host/start.py`, `test_start.py`), and verified live `/health`, `/`, and `/mcp` (`2,469,407` parcels, 58 public columns, Wellington search). 2026-12-13.
- T-142: Built public launch, API/MCP documentation, examples, and NZ/Australia waitlist page at [`site/docs.html`](site/docs.html), wired into `site/map.html`, `site/terms.html`, `site/build_map.py`, and `site/publish_full.sh`, with automated tests ([`site/test_docs.py`](site/test_docs.py)) and live desktop/mobile browser QA. 2026-12-13.
- T-141 (step 1) & D-32: Recorded commercial launch-and-validate plan (`D-32`), froze speculative pre-launch layers, restored `national_compare.py` + `publish` job inside [`.github/workflows/national.yml`](.github/workflows/national.yml) (zero laptop dependency), and re-enabled the monthly `National index` workflow ([PR #2](https://github.com/aashtonnz/land-query/pull/2)). 2026-12-13.
- Return to `aashtonnz` accounts and sync working practices to entry 44: updated 12 code/workflow/site/test files from `sidnetski-org` to `aashtonnz`, recorded D-31, updated `AGENTS.md`/`STYLE.md`/`README.md`/`SPENDING.md`, moved open-task detail to `PLAN.md`, and archived Done items older than two weeks to [`TASKS-archive.md`](TASKS-archive.md) ([PR #1](https://github.com/aashtonnz/land-query/pull/1)). 2026-12-13.
- T-129, T-127: Closed by the move to Sid (D-29; subsequently superseded by D-31). 2026-12-02.

Retired: T-22 (replaced by QA checks in T-21), T-23 (replaced by T-36), T-130 (handover to Sid superseded by D-31; remaining return work split into T-140 and T-141). Dropped: valuation objection letter generator (built on dropped domains).
