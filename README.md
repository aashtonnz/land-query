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

- **Public map & launch docs (`https://landquery.totaralabs.com/`, [`site/`](site/))**: whole-country WebGL 2 parcel map served over HTTPS via GitHub Pages (`gh-pages`) with API/MCP documentation, copy-paste examples, and an NZ/Australia interest form at [`/docs.html`](https://landquery.totaralabs.com/docs.html) and terms at [`/terms.html`](https://landquery.totaralabs.com/terms.html).
- **Hosted read-only MCP & CSV export API (`https://api.landquery.totaralabs.com/mcp`, [`service/`](service/))**: stateless Streamable HTTP MCP server running on Google Cloud Run (`us-west1`, scale-to-zero, managed via `aashtonnz/infrastructure`) serving 2.47 million NZ parcels and 58 licence-cleared columns (`about`, `columns`, `parcel`, `search`, `export`), plus local/Docker self-hosting (`service/server.py`, `service/host/`). Public mode withholds personal-key columns such as title references and title types.
- **National parcel index ([`pipeline/national_index.py`](pipeline/national_index.py), [`national.yml`](.github/workflows/national.yml))**: about 2.47 million New Zealand primary parcels compiled from LINZ data (parcels, title counts, building outlines, addresses, road frontage, coast distance, easements, water share, and 10 m terrain/slope/flow), Stats NZ district boundaries, open zoning from 13 councils, and flood/coastal hazard layers from 5/3 councils. Rebuilt monthly on the 3rd and checked against the previous build before publishing.
- **Council deep builds ([`kapiti.yml`](.github/workflows/kapiti.yml), [`porirua.yml`](.github/workflows/porirua.yml), [`tile.yml`](.github/workflows/tile.yml))**: full 1 m LiDAR and council-overlay compilations for Kāpiti Coast (27,284 parcels, ~105 columns including sun, roof planes, flow, earthworks and three waters) and Porirua City (21,954 parcels, 94 columns without three waters), plus a single-tile workflow (`tile.yml`) and on-demand 1 m parcel reports (`pipeline/parcel_report.py`, [`report.yml`](.github/workflows/report.yml)).
- **Area ladder & walking distances (`pipeline/areas.py`, `pipeline/walking.py`)**: Stats NZ 2023 geographies (`meshblock` → `NZ`) with NZDep2023 deprivation deciles, plus OpenStreetMap network walking distances to schools, bus stops, supermarkets, GPs, parks and coastline (released separately under ODbL).
- **Maintenance & publish workflows**: [`site-publish.yml`](.github/workflows/site-publish.yml) builds the map and deploys static tiles to Cloudflare Workers Static Assets + `gh-pages`; [`finish.yml`](.github/workflows/finish.yml) reapplies row-level publishing rules to council results without a full rebuild; [`sources.yml`](.github/workflows/sources.yml) checks upstream source schemas, record counts, and edit dates weekly (snapshots pushed to `source-checks` in `aashtonnz/land-query-data`).
- **Additional national layers in code**: extra council zoning (7 more councils queued for the next national build), tsunami evacuation zones, liquefaction, DOC conservation land, DOC open tracks, Stats NZ jobs/dwellings by area, and a building/resource consents matcher prototype (`pipeline/consents.py`) are built and tested on fixtures (live rollouts frozen until the 30-day post-launch demand review, D-32).
- **Archived prototype ([`archive/prototype-2026-11/`](archive/prototype-2026-11/))**: original 96-domain design prototype kept for reference only; its data is fictional.

## What is planned

Tracked on [`TASKS.md`](TASKS.md) and [`PLAN.md`](PLAN.md):
- Finishing the remaining account migration items: running [`site-publish.yml`](.github/workflows/site-publish.yml) onto the owner's Cloudflare account and swapping `LINZ_API_KEY` / `STATSNZ_API_KEY` before the 3 Jan national rebuild.
- 30-day post-launch demand review across New Zealand and Australia (NSW/VIC), using real usage and waitlist responses to pick the first paid wedge (Pro API / bulk CSV exports / 1 m LiDAR reports / consents) or expand into Australia.
- Written open-licence confirmation from Auckland, Wellington City, and other councils (`T-35`).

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
