---
nrhp_ref: 02000824
nrhp_refs_all:
- 02000824
name: Balfour--Gutherie Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 733 SW Oak St.
gers_id: 546e0c9d-64d7-42c8-a061-6d9730c2572c
status: finished
publishable: true
held_reason: null
lon: -122.67887117999999
lat: 45.52241352
eave_height_m: 9.75
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000824.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000824.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000824
  review: pipeline/manual-review/02000824-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000824.py
model_file: models/oregon/multnomah/models-by-gers/546e0c9d-64d7-42c8-a061-6d9730c2572c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67887117999999
  lat: 45.52241352
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000dde45c2f72ab5ec031f1a20adac246409786866a6fab5ec056606d31e4c24640cb2b7c2274ab5ec05c936e4be4c24640e8e2ca3475ab5ec066a208a9dbc24640dde45c2f72ab5ec031f1a20adac24640
  bbox:
  - -122.6790287
  - 45.5222791
  - -122.6786753
  - 45.522592
  index_anchor_offset_m: 4.99
---

# 02000824 — Balfour--Gutherie Building

733 SW Oak St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `546e0c9d-64d7-42c8-a061-6d9730c2572c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000824.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Render1: flat-roof fan read as sloped dark roof - replaced with parapet band + flat deck, added window mullions. Column count distributed by bay divisions (13 total in text, corners shared); window mullion subdivision simplified
- Grade change (plinth 3ft SE to 6ft NW) shown as uniform plinth; north height 37ft noted not modelled as slope

## Judge / review summary

independentReview: recorded (separate agent)
