---
nrhp_ref: 03001479
nrhp_refs_all:
- 03001479
name: Mountain House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 1148 Old Highway 99 South
gers_id: c54567f9-2bad-4bee-80f7-6e11f4990468
status: finished
publishable: true
held_reason: null
lon: -122.60947228888888
lat: 42.12567201111111
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001479.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001479.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001479
  review: pipeline/manual-review/03001479-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/03001479.py
model_file: models/oregon/jackson/models-by-gers/c54567f9-2bad-4bee-80f7-6e11f4990468.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.60947228888888
  lat: 42.12567201111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000b7eba52902a75ec0c44f2d6c171045409399c1ce03a75ec0782ee7ad151045405e2d776602a75ec04ae4ccc012104540a6cb07a900a75ec007793d98141045402ff7c95100a75ec073d30be31310454048c9062dffa65ec0fbf89518151045405385f53501a75ec0649de0511910454082a7357202a75ec0d644550218104540b7eba52902a75ec0c44f2d6c17104540
  bbox:
  - -122.6096074
  - 42.1255723
  - -122.6093247
  - 42.1257727
  index_anchor_offset_m: 1.97
---

# 03001479 — Mountain House

1148 Old Highway 99 South, Ashland, Jackson County, Oregon.

Status **finished**. GERS `c54567f9-2bad-4bee-80f7-6e11f4990468`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001479.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
