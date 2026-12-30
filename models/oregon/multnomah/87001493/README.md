---
nrhp_ref: '87001493'
nrhp_refs_all:
- '87001493'
name: Ormonde Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2046--2048 NW Flanders
gers_id: 66478de6-d6c5-48e3-b8f6-40257bf70380
status: finished
publishable: true
held_reason: null
lon: -122.69339146153847
lat: 45.52541814615385
eave_height_m: 10.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001493
  review: pipeline/manual-review/87001493-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001493.py
model_file: models/oregon/multnomah/models-by-gers/66478de6-d6c5-48e3-b8f6-40257bf70380.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69339146153847
  lat: 45.52541814615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000b6fbb03962ac5ec0c99f5edf3dc34640459f8f3262ac5ec0882cd2c43bc34640172aff5a5eac5ec08e5fd3de3bc346403ba4bd665eac5ec05d2beb483fc34640cabac9b95eac5ec09eec66463fc34640cad1d2cb5eac5ec0e386849444c346409f7d9bb45fac5ec0d149a58e44c346406add06b55fac5ec0cb72c8bc44c346403320313061ac5ec0d177b7b244c346409f605a2f61ac5ec0c511b57e44c3464069eb3b1a62ac5ec0b3d4d57844c3464015d6d70462ac5ec0e670523d3ec34640b6fbb03962ac5ec0c99f5edf3dc34640
  bbox:
  - -122.6934952
  - 45.5252615
  - -122.693259
  - 45.5255352
  index_anchor_offset_m: 3.34
---

# 87001493 — Ormonde Apartment Building

2046--2048 NW Flanders, Portland, Multnomah County, Oregon.

Status **finished**. GERS `66478de6-d6c5-48e3-b8f6-40257bf70380`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001493.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
