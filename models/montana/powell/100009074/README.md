---
nrhp_ref: '100009074'
nrhp_refs_all:
- '100009074'
name: Robworth Apartments
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 625 Main St.
gers_id: 19f9440c-6dcd-473b-a9cf-eb05076f33ff
status: finished
publishable: true
held_reason: null
lon: -112.7350812
lat: 46.39599716
eave_height_m: 6.06
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009074
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Good overall fit: OSM rectangle ~23.4x25.1m followed; two-story east back porch
    inset inside footprint east edge, rear wall set in 3.2m from polygon edge. Entrance stair/canopy project
    west of facade.'
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100009074.py
model_file: models/montana/powell/models-by-gers/19f9440c-6dcd-473b-a9cf-eb05076f33ff.gltf
index: models/montana/powell/index.yaml
anchor:
  lon: -112.7350812
  lat: 46.39599716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000042435abe092f5cc007b06df6ac32474043fe3e88092f5cc0dfbb7262b4324740b77bb94f0e2f5cc0cddab7a4b4324740ed6069850e2f5cc0f5ceb238ad32474042435abe092f5cc007b06df6ac324740
  bbox:
  - -112.7352613
  - 46.3959034
  - -112.7349568
  - 46.3961378
  index_anchor_offset_m: 3.36
---

# 100009074 — Robworth Apartments

625 Main St., Deer Lodge, Powell County, Montana.

Status **finished**. GERS `19f9440c-6dcd-473b-a9cf-eb05076f33ff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009074.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- restrained Neoclassical style building (Historic Montana item 3660)
- original building featured full-height round columns with capitals on each side of the recessed nine-light foyer door with matching sidelights
- An open two-story back porch connected the building's wings and foyers
- fifteen units; first-and second-floor apartments; daylight basement units
- Nomination photos: facade 10 upper/8 lower windows, segmental-arch recessed entry, east first-floor porch looking north

## Footprint mismatch

Good overall fit: OSM rectangle ~23.4x25.1m followed; two-story east back porch inset inside footprint east edge, rear wall set in 3.2m from polygon edge. Entrance stair/canopy project west of facade.

## Gaps

- NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked 2026-12-17 sequentially with 2s pauses); no nomination text/photos read. Montana SHPO ArcGIS nomination-PDF download approval timed out 2026-12-17 and was not retried - needs user approval to fetch the final nomination for verification.
- Evidence is Historic Montana item 3660 sign text + 3 nomination photos; side elevations inferred
- Original full-height columns + curved entablature (sign text) are gone; modern black metal canopy modeled as photographed
- Rear wall is red brick in porch photo vs buff facade; single wall material used, not distinguished
- Heights by photo proportion: parapet 8.5m; Overture ML height 6.06m rejected as below 2 floors + daylight basement + parapet
- Entrance centred slightly south of facade midpoint per photo window rhythm; exact bay spacing approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
