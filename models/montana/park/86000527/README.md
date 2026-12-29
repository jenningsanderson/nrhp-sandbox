---
nrhp_ref: '86000527'
nrhp_refs_all:
- '86000527'
name: Cooke City Store
state: montana
county: Park
county_slug: park
city: Cooke City
address: Main St.
gers_id: bd149156-e84d-4699-a41f-644ca9c92ccd
status: finished
publishable: true
held_reason: null
lon: -109.9345636
lat: 45.019233
eave_height_m: 9.0
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000527.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000527.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000527
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000527.py
model_file: models/montana/park/models-by-gers/bd149156-e84d-4699-a41f-644ca9c92ccd.gltf
index: models/montana/park/index.yaml
---

# 86000527 — Cooke City Store

Main St., Cooke City, Park County, Montana.

Status **finished**. GERS `bd149156-e84d-4699-a41f-644ca9c92ccd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000527.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- TEXT-vs-PHOTO: west upper text 'five 2/2, two paired' vs photo p.3 four openings single/pair/pair/single (6 lights) - sculpted per photo, flagged.
- Front parapet 7.9m/rear eave 6.9m by photo ratio vs 9.96m front; no Overture height, generic 9.0m rejected. False-front slope inferred from photos.
- Sign lettering not modeled (blank boards, no photo textures); interior patterned metal/shelving not modeled.
- Footprint parallelogram 9.96x30.5m matches 1907 doubling (~100ft); boardwalk projects beyond footprint per photo.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
