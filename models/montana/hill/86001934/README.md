---
nrhp_ref: '86001934'
nrhp_refs_all:
- '86001934'
name: Carnegie Public Library
state: montana
county: Hill
county_slug: hill
city: Havre
address: 447 Fourth Ave.
gers_id: 0a32b89c-7fc6-4ee5-b9d3-37693ae06357
status: finished
publishable: true
held_reason: null
lon: -109.6771784
lat: 48.5491866
eave_height_m: 5.0
total_height_m: 8.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001934.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001934.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001934
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: OSM rectangle 18.6m front x 13.6m deep vs text 60x40ft (18.3x12.2m); front
    fits, depth ~1.4m generous. Model uses footprint as-is, west front on long edge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86001934.py
model_file: models/montana/hill/models-by-gers/0a32b89c-7fc6-4ee5-b9d3-37693ae06357.gltf
index: models/montana/hill/index.yaml
anchor:
  lon: -109.6771784
  lat: 48.5491866
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000008718af79556b5bc08b36c7b94d4648407fd93d79586b5bc091f3fe3f4e4648406d54a703596b5bc0a52e19c74846484075931804566b5bc09f71e140484648408718af79556b5bc08b36c7b94d464840
  bbox:
  - -109.677308
  - 48.54908
  - -109.677092
  - 48.549263
  index_anchor_offset_m: 2.31
---

# 86001934 — Carnegie Public Library

447 Fourth Ave., Havre, Hill County, Montana.

Status **finished**. GERS `0a32b89c-7fc6-4ee5-b9d3-37693ae06357`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001934.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one story, buff-colored brick building raised one-half story above grade
- main floor is raised about six feet above grade
- Twelve concrete steps lead up to the main entrance
- Surmounting the entrance is a pediment with a slightly raking cornice
- wide, concrete beltcourse encircles the entire building
- four paired windows with concrete sills, but they are 8/1 double hung sash and have small, 14-light transoms

## Footprint mismatch

Minor: OSM rectangle 18.6m front x 13.6m deep vs text 60x40ft (18.3x12.2m); front fits, depth ~1.4m generous. Model uses footprint as-is, west front on long edge.

## Gaps

- Heights parapet 7.15m/pediment 7.65m/hip ridge 7.95m/chimneys 8.45m from text 6ft raise + 12-15ft main floor + photo; Overture area-default 5.0m rejected.
- Frieze lettering represented as blank trim panel (no text geometry); circular motifs as discs.
- 12 steps grouped as 7 render steps; side upper window count from photos pp.3/7.
- Footprint depth 13.6m vs text 40ft=12.2m.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
