# Plan

Full descriptions, progress history, and remaining work for open tasks on [`TASKS.md`](TASKS.md). Scope: decision D-12 ([`DECISIONS.md`](DECISIONS.md), [reset proposal](docs/proposals/2026-11-06-reset.md)) and D-31 (return to owner's accounts and infrastructure).

## Waiting on you

- **T-140: Complete Sid disentanglement — domain, Cloudflare Workers, and API keys (D-31, D-32)**
  Code and data repositories are back at `aashtonnz/land-query` and `aashtonnz/land-query-data`, `totaralabs.com` is registered, and active code/tests/terms now point to `https://landquery.totaralabs.com` (2026-12-13). Remaining Sid tie-ins to cut completely:
  - **DNS & GitHub Pages:** Add DNS-only `CNAME` `landquery.totaralabs.com` → `aashtonnz.github.io`, then switch `gh-pages/CNAME` off `landquery.sidnetski.com` and publish `docs.html` + updated `terms.html`/`index.html` to `gh-pages`.
  - **Cloudflare account:** Move full-country map data (`landquery-data`) and the free MCP Worker (`landquery-mcp`, `account_id` in `service/free/worker/wrangler.toml`) off Sid's Cloudflare account (`seal-relay.workers.dev`) onto your own Cloudflare account.
  - **GitHub secrets:** Replace `LINZ_API_KEY` and `STATSNZ_API_KEY` on `aashtonnz/land-query` with your own free Koordinates keys (currently Sid's keys from 2 Dec), and rotate `DATA_DEPLOY_KEY` if you want a clean slate.

- **T-126: Host the full query and export service**
  [Proposal](docs/proposals/2026-11-16-hosted-service.md) (updated 2026-12-13 under D-31/D-32). Ready in code: stateless MCP over HTTP with rate limiting, district/region scope, CSV export with sidecar (`REPORT.md`), and a container (`service/host/Dockerfile`) that serves the newest published national index. Service review (16 Nov) done and serious findings fixed ([findings](docs/findings/2026-11-16-service-review.md)).
  - **Recommended option (D-31):** GCP Cloud Run via `aashtonnz/infrastructure` (`modules/cloud-run-gcp/`, 2 GB RAM, hard `max_instances` cap, scale-to-zero ~NZ$0–$2/mo at low traffic, `app = "land-query"` billing label), pre-preparing the ~240 MB parquet into GCS so cold starts take a few seconds.
  - **Alternatives:** Fly.io (~US$12/mo always-on, 2 GB) or Hetzner (~€5/mo with VM upkeep). Do not co-locate on the existing `e2-micro` Personal Suite VM (1 GB RAM, Tailscale-only).

- **T-35: Confirm council licences in writing**
  Owner-only contact ([drafts](docs/drafts/2026-11-18-council-licence-requests.md)):
  - Auckland: zoning layer is CC BY 4.0 but restricts copying (23% of NZ parcels, biggest single gain).
  - Wellington City: 2024 zones carry no open licence.
  - KCDC and GWRC: 13 of 28 source rows rely on a portal-wide CC BY 4.0 statement.
  - Palmerston North: terms to be read first.

- **T-83: Next full Kāpiti rebuild**
  Adds the LiDAR warning column (`unmapped_structure_m2`, D-19) and restores parcel 3818065's values. Free on GitHub Actions since the repo is public (D-24). Batch with the next change needing new source data, or trigger on demand.

## Next (Launch bar, D-32)

- **T-141: Replace legacy Sid-laptop publish/refresh scripts with GitHub Actions (D-31, D-32)**
  Step 1: restore the compare-and-publish job directly in `.github/workflows/national.yml` (publishing stripped `national-*` releases directly to `aashtonnz/land-query` with `github.token` — zero extra secrets, zero laptop, automatically consumed by `service/host/start.py`) and re-enable `national.yml` before the 3 Jan build. Step 2: once the new Cloudflare account/domain (`T-140`) is ready, move map/free-MCP deploys off `site/publish_full.sh` and `service/laptop/`.

- **T-142: Public launch/docs/examples page + interest/waitlist form (D-32)**
  Build a clean, calm, Style-guide-v1.2 landing and API/MCP documentation page beside the live map: clear examples of parcel lookups, area search, and CSV export, plain disclaimers ("compiled public facts, not advice / not a LIM"), and a lightweight self-serve interest/waitlist form letting visitors pick what they'd pay for (Pro API, bulk district CSV exports, 1 m LiDAR site reports, consents data, Australia NSW/VIC early access) plus an open "what do you need?" note.

- **T-143: Cloud Run module & `apps/land-query/` in `aashtonnz/infrastructure` (D-31, D-32)**
  Draft reusable `modules/cloud-run-gcp/` (hard `max_instances` cap, scale-to-zero, OTel/standard logging, mandatory `app`/`env`/`tier`/`managed_by` labels, GCS bucket for pre-prepared parquet) and `apps/land-query/` in `aashtonnz/infrastructure`. Do not link billing or run `tofu apply` until `T-126` is approved.

- **T-144: Gate — 30-day post-launch demand review (D-32)**
  Thirty days after public launch, review real map/API usage and waitlist/interest responses across NZ and Australia. If one wedge shows clear pull, spin up an NZ Ltd company (~NZ$130) + Merchant of Record (Polar/Paddle) and build the paid tier; if NZ pull is thin, actively test Australia (NSW/VIC) demand before deciding whether to double down or park.

## Frozen until post-launch review (T-144, D-32)

- **T-136: First paying customer**
  [Proposal](docs/proposals/2026-12-04-first-paying-customer.md); zoning site-finder judged no-go (4 Dec); direction shifted to "Shovels for NZ" plus scoped condition search + export:
  - **Consents layer (4 Dec):** [design](docs/proposals/2026-12-04-consents-layer.md) and `pipeline/consents.py` built (schema without names, contacts or free text; parcel matching by coordinates, LINZ address, legal description; store, area roll-ups, weekly alert CSV; 32 tests on fixtures). Needs one real council list and licence check, match-rate test, and owner call on parcel-level vs. area-only alerts.
  - **Step 2 search + export (merged 5 Dec, [`REPORT.md`](REPORT.md)):** `search` takes `district` or `region` by the area ladder's exact name or code (macron/case tolerant, unknown names refused with closest matches), joined as scope-only columns (never served, never in the free Worker). `service/export.py` (function, MCP tool `export`, CLI) writes deterministic CSV + sidecar (query, build, column meanings, per-council sources/credits/licences, notices, CSV formula guard). Caps: 5,000 rows (1,000 with >20 columns or note columns), <0.7 s per call on a 2.47M stand-in.
  - **Remaining:** time on real national results (`service/perf/scope_timings.py`), re-prepare live service with area files, owner decisions on row caps / sidecar vs. CSV header / Windows Excel UTF-8 BOM / bulk extracts, payment route, and first outreach.

- **T-131: Confirm remaining demand deep-dive licences**
  Mostly done 2026-12-03 ([licences.md](docs/research/demand-2026-12-03/licences.md), [deep dive](docs/research/demand-2026-12-03/README.md)): Stats NZ (boundaries, business demography, regional GDP), Māori land spatial data, and NZTA traffic counts confirmed CC BY 4.0. Still open: Education Counts (school directory and equity index — licence unknown) and Treaty right-of-first-refusal land (no dataset found).

- **T-132: Area ladder (meshblock → NZ) and NZDep2023**
  - Step 1 done 2026-12-03 (`pipeline/areas.py`, released as `areas-2026-12-03` in `land-query-data`): 2,469,926 of 2,470,026 parcels placed in a 2023 meshblock (100 on outlying islands), 99.98% district agreement, 2,457,217 parcels with NZDep2023 decile, 93,025 area rows.
  - Step 2 (map) live 2026-12-03; Step 2b (map panel + query service `area` field) and Step 3 fresh-eyes review fixes ([review](docs/reviews/2026-12-04-area-ladder-review.md)) merged 4–5 Dec (fixed zoomed-out decile averaging, missing-point crash, duplicate counting, stale joins, and stopped drawing decile per parcel on the map; `--areas-if-present` wired into prepare/host).
  - **Remaining:** deploy the prepared area files to the live query service; resolve review finding 9; owner sign-off before outside use on finding 6 (decile search policy) and finding 8 (credit licence link and change notice). The "world" rung waits for Australia (`T-27`).

- **T-133: National zoning in one schema**
  [Scope](docs/proposals/2026-12-03-national-zoning-scope.md). `zone_standard` done 3 Dec (257,956 of 542,268 zoned parcels mapped to National Planning Standards names). Added to `pipeline/zoning.py` for the 3 Jan national build: Tasman, Rotorua ("A deferred B" classed by A), Rangitīkei, Hurunui, Ashburton, Waitaki (~80k parcels), and Waimakariri (2025 decisions layer, CC BY 4.0). Co-Lab's Matamata-Piako and Hamilton carry no licence.
  - **Remaining:** verify 3 Jan build output and map credits; investigate Selwyn, Waikato (current layers not found), Timaru, Mackenzie, Kaikōura (plan status unclear), and Waimate (town zones only).

- **T-134: National hazards coverage**
  National layers bar commercial use ([research](docs/research/2026-12-04-national-hazards.md)), so coverage is built from council layers with safe keep-last refetch (`pipeline/keep_last.py`) and 90-day `hazards-prev` artifact in `national.yml`.
  - **Done in code (4–5 Dec):** tsunami evacuation zones for Wairarapa, Marlborough, Nelson Tasman, and Christchurch (`pipeline/tsunami.py`, [proposal](docs/proposals/2026-12-04-tsunami-zones.md)); liquefaction (`pipeline/liquefaction.py`) for Tasman (Level A), Auckland (Level B calibrated, `Undetermined` kept distinct), and Christchurch (Levels A–C); wired into `prepare_national.py --tsunami/--liquefaction`, map, and query services.
  - **Remaining:** run first live fetches for tsunami and liquefaction (Auckland & Christchurch only fixture-tested so far), schedule monthly refresh (`T-141`), deploy to live services, then add fault zones, more flood councils, and more liquefaction councils.

- **T-135: Walking distances (OSM, ODbL)**
  Network distance on OpenStreetMap paths to nearest school, bus stop, supermarket, GP, park, and coast ([note](docs/proposals/2026-12-04-walking-distances.md)). Never straight-line; no routes/directions.
  - **Done:** `pipeline/walking.py` built nationally (5 min), live on the map (4 Dec), released under ODbL as `walking-2026-12-01`; monthly refresh script `site/walk_refresh.sh` and `pipeline/walk_check.py` built and tested with stand-ins (5 Dec).
  - **Remaining:** wire walking columns into the deployed query service, replace the legacy laptop refresh timer (`T-141`), update the map's release link when newer releases ship, and add school zones / equity index after `T-131`.

- **T-139: Other top-10 layers from demand deep dive**
  In priority order: land cover (LCDB v6), crime by meshblock (Police, CC BY — parked), jobs/industry/dwellings (Stats NZ), conservation land and tracks (DOC), Māori land and RFR (after `T-131`).
  - **Done in code (5 Dec, tested on fixtures/stand-ins):**
    - DOC Public Conservation Land (`pipeline/conservation.py`, [note](docs/proposals/2026-12-05-conservation-land.md), CC BY 4.0, keep-last refetch, map short note + service full note).
    - DOC Tracks (`pipeline/tracks.py`, [note](docs/proposals/2026-12-05-doc-tracks.md), CC BY 4.0, `USER_STATUS == OPEN` only, straight-line distance capped at 5 km, acquisition date notice).
    - Stats NZ business demography (Feb 2026) and new dwellings consented by SA2 2023 (`pipeline/area_stats.py`, CC BY 4.0, wired into map panel Area group and service parcel `area`).
  - **Remaining:** run first live fetches/builds and publish (`T-141`), then pick up LCDB v6 and remaining layers.

## Planned

- **T-138: Terms page live publish**
  `site/terms.html` built 5 Dec and repo links updated to `aashtonnz/land-query` on 13 Dec (information only, no warranty, nil liability cap, land not people, credits/licences). Linked from map footer, `about`, and `GET /`. Needs live deploy once `T-140` settles the site domain (and update liability wording before taking payment under `T-136`).

- **T-137: Unlocks on national layers**
  Once `T-132`–`T-135` are live and deployed: country-wide condition search, parcel change alerts, and bulk screening, ranked against the demand list.

- **T-110: Remaining parcel-report survey-edge check**
  Measure at the next council rebuild whether Kāpiti/Porirua builds should also empty sun and view values near a survey edge (all other findings from reviews 16–17 closed 16 Nov; [review](docs/findings/2026-11-09-national-review.md)).

## Later / ideas (detail)

- **T-26: Free query service hardening**
  Cloudflare Workers static-asset MCP built 3 Dec ([design](docs/proposals/2026-12-03-free-query-service.md)), reviewed and fixed 5 Dec ([review](docs/reviews/2026-12-05-free-service-review.md)), and packed from 17,377 files down to ~5,850 (median ~10 ms CPU on Cloudflare, byte-identical across 9,509 queries; [report](service/free/REPORT.md)). Remaining before public announcement: put `/mcp` behind a Cloudflare WAF rate-limiting rule and migrate off Sid's Cloudflare account (`T-140`). Document uploads remain deferred for privacy/licence reasons.

- **T-27: Australia expansion**
  After NZ's national index and top-10 layers (`T-131`–`T-135`, `T-139`) are solid and updated monthly. One state at a time, NSW first (~15M parcels nationally, ~12 GB map data). Desk research done for NSW ([findings](docs/findings/2026-11-16-nsw-sources.md), needs Spatial Services licence/bulk confirmation via owner) and Victoria/Queensland ([findings](docs/findings/2026-11-22-vic-qld-sources.md), unverified on official pages).
