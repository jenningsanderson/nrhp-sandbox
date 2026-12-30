---
nrhp_ref: '80003378'
nrhp_refs_all:
- '80003378'
name: West's Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 701--707 SE Grand Ave.
gers_id: 99c4a756-c7a5-4325-9cf9-49f8bd6a9881
status: finished
publishable: true
held_reason: null
lon: -122.66108101428571
lat: 45.51780785714286
eave_height_m: 8.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003378
  review: pipeline/manual-review/80003378-REVIEW.md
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
source_script: pipeline/manual/80003378.py
model_file: models/oregon/multnomah/models-by-gers/99c4a756-c7a5-4325-9cf9-49f8bd6a9881.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66108101428571
  lat: 45.51780785714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d34785564caa5ec06986f99749c246406bb2eb8351aa5ec034cf5b8649c246400c93a98251aa5ec0c3a3e8dc48c246406596f37b51aa5ec0a14f3f0345c24640d1aba69050aa5ec0f44d9a0645c24640978bf84e4caa5ec0d706dd1445c24640d34785564caa5ec06986f99749c24640
  bbox:
  - -122.6612253
  - 45.5177311
  - -122.6609075
  - 45.5178709
  index_anchor_offset_m: 2.2
---

# 80003378 — West's Block

701--707 SE Grand Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `99c4a756-c7a5-4325-9cf9-49f8bd6a9881`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003378.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
