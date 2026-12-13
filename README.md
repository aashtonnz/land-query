# `land-query`

An area-queryable land and building fact service for New Zealand parcels, built from open government data. AI agents and analysts ask questions such as "which residential parcels over 800 m² are flat, outside flood overlays, and can drain to a sewer by gravity?", and receive parcel rows in which every value carries its source, fetch time, licence, kind (published, derived or modelled) and a fit-for-parcel flag.

This project follows [ai-working-practices](https://github.com/aashtonnz/ai-working-practices):
- Agent instructions: [`AGENTS.md`](AGENTS.md)
- Task board: [`TASKS.md`](TASKS.md)
- Decision log: [`DECISIONS.md`](DECISIONS.md)
- Risk list: [`RISKS.md`](RISKS.md)
- Plan details: [`PLAN.md`](PLAN.md)
- Sources, licences and column definitions: [`SOURCES.md`](SOURCES.md)
- Style note: [`STYLE.md`](STYLE.md)

## What exists now

- **National parcel index ([`pipeline/national_index.py`](pipeline/national_index.py), [`national.yml`](.github/workflows/national.yml))**: about 2.47 million New Zealand primary parcels compiled from LINZ data (parcels, title counts, building outlines, addresses, road frontage, coast distance, easements, water share, and 10 m terrain/slope/flow), Stats NZ district boundaries, open zoning from 13 councils, and flood/coastal hazard layers from 5/3 councils. Rebuilt monthly on the 3rd and checked against the previous build before release.
- **Council deep builds ([`kapiti.yml`](.github/workflows/kapiti.yml), [`porirua.yml`](.github/workflows/porirua.yml), [`tile.yml`](.github/workflows/tile.yml))**: full 1 m LiDAR and council-overlay compilations for Kāpiti Coast (27,284 parcels, ~105 columns including sun, roof planes, flow, earthworks and three waters) and Porirua City (21,954 parcels, 94 columns without three waters), plus a single-tile workflow (`tile.yml`) and on-demand 1 m parcel reports (`pipeline/parcel_report.py`, [`report.yml`](.github/workflows/report.yml)).
- **Area ladder & walking distances (`pipeline/areas.py`, `pipeline/walking.py`)**: Stats NZ 2023 geographies (`meshblock` → `NZ`) with NZDep2023 deprivation deciles, plus OpenStreetMap network walking distances to schools, bus stops, supermarkets, GPs, parks and coastline (released separately under ODbL).
- **Public map site ([`site/build_map.py`](site/build_map.py), [`site/map.js`](site/map.js))**: whole-country WebGL 2 parcel map served via GitHub Pages (`gh-pages`) backed by static map tiles on Cloudflare Workers.
- **Read-only MCP query services ([`service/`](service/))**:
  - Local / containerised DuckDB MCP server (`service/server.py`, `service/host/`) supporting parcel lookups, condition search (including district/region scope), and CSV export with provenance sidecars (`service/export.py`). Public mode serves only licence-cleared columns and withholds personal-key columns such as title references and title types.
  - Free Cloudflare Workers MCP service (`service/free/`) for parcel lookups and small-area box searches packed under Cloudflare's 20,000-asset free limit.
- **Maintenance workflows**: [`finish.yml`](.github/workflows/finish.yml) reapplies row-level publishing rules to council results without a full rebuild; [`sources.yml`](.github/workflows/sources.yml) checks upstream source schemas, record counts, and edit dates weekly (snapshots pushed to `source-checks` in `aashtonnz/land-query-data`).
- **Additional national layers in code**: extra council zoning (7 more councils queued for the next national build), tsunami evacuation zones, liquefaction, DOC conservation land, DOC open tracks, Stats NZ jobs/dwellings by area, and a building/resource consents matcher prototype (`pipeline/consents.py`) are built and tested on fixtures, awaiting live fetches and deployment.
- **Archived prototype ([`archive/prototype-2026-11/`](archive/prototype-2026-11/))**: original 96-domain design prototype kept for reference only; its data is fictional.

## What is planned

Tracked on [`TASKS.md`](TASKS.md) and [`PLAN.md`](PLAN.md):
- Completing the migration of the map domain, Cloudflare Workers, and scheduled publish/refresh workflows onto the owner's accounts.
- Optional hosted deployment of the full DuckDB query and CSV export service on GCP Cloud Run via `aashtonnz/infrastructure`.
- Live fetches and monthly refreshes for the new zoning, hazard, DOC, and Stats NZ layers, plus written council licence confirmations (especially Auckland and Wellington).
- First commercial workflow (scoped exports and/or consents alerts), and later expansion to Australia one state at a time.

## Run one tile

```bash
cd pipeline
pip install pyproj shapely rasterio numpy duckdb pandas requests scipy
python3 fetch_tile.py data && python3 fetch_lidar.py data && python3 fetch_parcels_kcdc.py data
LINZ_API_KEY=... python3 fetch_parcels.py data     # titles and easements (free LINZ Data Service key)
python3 compile_tile.py data && python3 inverse_queries.py data
```

Set `TILE_XMIN` and `TILE_YMIN` (NZTM2000, metres) to choose another tile, or run it on GitHub Actions:

```bash
gh api -X POST repos/aashtonnz/land-query/actions/workflows/tile.yml/dispatches -f ref=main \
  -f 'inputs[xmin]=1769000' -f 'inputs[ymin]=5468400'
```

## Data and licences

Most sources are Creative Commons Attribution 4.0 (CC BY 4.0), with OpenStreetMap-derived walking distances published separately under ODbL 1.0 and Wairarapa tsunami zones under CC BY 3.0 NZ. See [`SOURCES.md`](SOURCES.md) for each source's licence basis, update date, and whether its values are fit for use at parcel level. Facts describe land and buildings only — owner names are never collected.
