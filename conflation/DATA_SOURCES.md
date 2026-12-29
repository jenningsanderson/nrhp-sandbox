# Data sources

## Overture Maps

- Release: **2026-11-18.0**
- Catalog: https://stac.overturemaps.org/catalog.json
- Themes/types used:
  - `divisions/division_area` — Helena locality boundary
  - `buildings/building` — footprints and building attributes
  - `addresses/address` — address-point matching
  - `places/place` — place-point matching and importance
  - `transportation/segment` — road context
- The pipeline range-reads only overlapping GeoParquet row groups; see
  `pipeline/overture_reader.py`.
- Overture buildings include OpenStreetMap-derived data and other sources;
  per-building source datasets are preserved in the shipped properties and
  matching list. Follow Overture attribution requirements when publishing:
  https://docs.overturemaps.org/attribution/

## Derived data

- `public/data/buildings-*.geojson` — chunked in-boundary buildings with
  procedural-generation attributes, match status, readiness, issues, and
  mapping rank.
- `public/data/roads.geojson`, `public/data/boundary.geojson` — context.
- `public/data/matching-top500.json` — top mapping priorities for the UI.
- `public/data/matching-list-*.csv` — full ranked list in chunks; the UI
  reassembles one CSV download.
- `public/data/manifest.json` — counts, method, chunk inventory, limitations.

Heights, floors, roofs, palettes, and window grids marked estimated/inferred
in the data or UI are procedural inference, not source measurements.
