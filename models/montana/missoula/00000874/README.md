---
nrhp_ref: 00000874
nrhp_refs_all:
- 00000874
name: Lenox Flats
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 300-306 West Broadway
gers_id: a6b96fff-21e7-499e-b923-e346d5ab9629
status: finished
publishable: true
held_reason: null
lon: -113.99716642000001
lat: 46.873281
eave_height_m: 8.06
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000874.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000874.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000874
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/00000874.py
model_file: models/montana/missoula/models-by-gers/a6b96fff-21e7-499e-b923-e346d5ab9629.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99716642000001
  lat: 46.873281
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000005bf4a9bece7f5cc0e135f977c76f474063e6a7ddd47f5cc0032e7e09cb6f474093acc3d1d57f5cc0ff34fff9c76f47408abac5b2cf7f5cc0dd3c7a68c46f47405bf4a9bece7f5cc0e135f977c76f4740
  bbox:
  - -113.9974255
  - 46.8731814
  - -113.9969937
  - 46.8733837
  index_anchor_offset_m: 3.29
---

# 00000874 — Lenox Flats

300-306 West Broadway, Missoula, Missoula County, Montana.

Status **finished**. GERS `a6b96fff-21e7-499e-b923-e346d5ab9629`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000874.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, three story, masonry commerical building, with a flat roof, and a rubble foundation
- south side building facade is symmetrically organized into four bays
- cornice consists of plain wood upper fascia and ornamental corbelled dentilation over stretcher belt courses
- exterior post-and-beam three-story balcony with stairs, landings and walkways
- east end of the building is dominated by a centered, two-story wooden porch
- flat, stepped, parapeted roof has interior chimneys and skylights, and a white membrane-like roofing

## Gaps

- East porch and north balcony project beyond masonry footprint (photo-evidenced).
- Height photo-ratio; Overture ML 8.06m superseded.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
