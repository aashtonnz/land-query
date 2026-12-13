# Instructions for AI agents (`land-query`)

This project follows [ai-working-practices](https://github.com/aashtonnz/ai-working-practices). Read its `README.md` at the start of every conversation, and check its `CHANGELOG.md` at least once a day in longer work.

## Practices followed

- **Task board**: v1.14 ([`TASKS.md`](TASKS.md), [`DECISIONS.md`](DECISIONS.md), [`PLAN.md`](PLAN.md))
- **Style guide**: v1.2 ([`STYLE.md`](STYLE.md))
- **Risk list**: v1.1 ([`RISKS.md`](RISKS.md))
- **Fresh-eyes review**: v1.3, before work is offered outside and at milestones that much else rests on (first used as T-39; findings in [`docs/findings/2026-11-06-fresh-eyes-review.md`](docs/findings/2026-11-06-fresh-eyes-review.md))
- **Practices left out**: none — all four practices in `ai-working-practices` are followed.
- **Changelog checked to**: entry 44 (13 Dec 2026)

## Project rules

1. **Small, expected costs only (D-14, D-28, D-31)**: No paid APIs, paid cloud databases or paid LLM token calls. Use open government WFS/REST/STAC endpoints, GitHub Actions and local Python (DuckDB, NumPy, Shapely, Rasterio). Never link billing, enable a paid service, or create or resize a paid resource without first stating the estimated recurring cost and getting the owner's approval (Task board v1.14). Before anything that could cost money, estimate it and log the estimate and the actual cost in `docs/SPENDING.md`. GitHub Actions on the public `aashtonnz/land-query` is free; the private `aashtonnz/land-query-data` holds results and releases only. No surprise bills.
2. **No external contact**: Never email, message, or contact external people, councils, or organisations.
3. **Keep what exists separate from what is planned**:
   - **What exists now**: the live pipeline (`pipeline/`, real public data with provenance), the national parcel index (~2.47M parcels, `national.yml`), Kāpiti and Porirua deep builds (`kapiti.yml`, `porirua.yml`), the public map site (`site/`, `gh-pages`), the licence and column register (`SOURCES.md`), and the read-only query services (`service/` locally and `service/free/` on Cloudflare Workers). The original prototype is in `archive/prototype-2026-11/` and its data is fictional.
   - **What is planned**: migrating the site domain and scheduled builds cleanly onto the owner's accounts (`T-140`, `T-141`), optional Cloud Run hosting for the full query and export service via `aashtonnz/infrastructure` (`T-126`), first paying customer (`T-136`), council licence confirmation (`T-35`), and later Australia (`T-27`) — see [`TASKS.md`](TASKS.md) and [`PLAN.md`](PLAN.md).
   - **Scope (D-12)**: collect anything lawful whose source terms allow automated use; serve only licence-cleared data to outside users; mark each value published, derived or modelled; facts and inferences about land and buildings, never people; nothing invented. Never put invented facts against a real address, parcel, plan, title, consent, company or person.
4. **Git**: agents may commit, push and merge to `main` without asking first (owner's standing permission, 2026-11-06). Work on a branch and merge when the change is complete and the board is updated.
5. **Secrets and heavy runs**: the LINZ key is the `LINZ_API_KEY` repository secret on GitHub, not a session variable. Run data fetches and tile compiles through `.github/workflows/tile.yml` (start it with `gh api -X POST repos/aashtonnz/land-query/actions/workflows/tile.yml/dispatches -f ref=main -f 'inputs[xmin]=…' -f 'inputs[ymin]=…'`; results land on the `tile-results` branch of `aashtonnz/land-query-data`). Never ask for the key in chat. Since D-31 the repositories are `aashtonnz/land-query` (public, code) and `aashtonnz/land-query-data` (private, results).
6. **Raw facts + deterministic physics**: Store unopinionated statutory and physical primitives plus reproducible physics outputs (`SIM-01` to `SIM-12`) and cross-check reconciliation flags (`D79–D84`), rather than subjective scores.
