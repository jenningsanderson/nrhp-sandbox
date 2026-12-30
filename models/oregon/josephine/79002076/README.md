---
nrhp_ref: '79002076'
nrhp_refs_all:
- '79002076'
name: Croxton, Thomas, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 1002 NW Washington Blvd.
gers_id: 3e14a810-7d8e-4844-aff8-c537251b9307
status: finished
publishable: true
held_reason: null
lon: -123.32554027777779
lat: 42.44807013333334
eave_height_m: 6.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002076
  review: pipeline/manual-review/79002076-REVIEW.md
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
source_script: pipeline/manual/79002076.py
model_file: models/oregon/josephine/models-by-gers/3e14a810-7d8e-4844-aff8-c537251b9307.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32554027777779
  lat: 42.44807013333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000403ed7add4d45ec00fdcdcf357394540bdbbdfb2d4d45ec0e48409a3593945404cec9051d4d45ec0a3c38da55939454052088959d4d45ec07880272d5c3945408ca438a2d6d45ec000080e1e5c3945404be3bca4d6d45ec06b5ca4f55c394540a4fa7376d7d45ec0591fc5ef5c3945406222ef66d7d45ec0446568e157394540403ed7add4d45ec00fdcdcf357394540
  bbox:
  - -123.3256508
  - 42.4479944
  - -123.3254589
  - 42.4481494
  index_anchor_offset_m: 2.11
---

# 79002076 — Croxton, Thomas, House

1002 NW Washington Blvd., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `3e14a810-7d8e-4844-aff8-c537251b9307`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002076.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
