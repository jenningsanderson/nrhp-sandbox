---
nrhp_ref: '79002064'
nrhp_refs_all:
- '79002064'
name: Beach, Baldwin, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 348 Hargadine St.
gers_id: e072bf81-8067-4afb-9f11-ebed485c037c
status: finished
publishable: true
held_reason: null
lon: -122.71151951428571
lat: 42.194161671428574
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002064
  review: pipeline/manual-review/79002064-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002064.py
model_file: models/oregon/jackson/models-by-gers/e072bf81-8067-4afb-9f11-ebed485c037c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71151951428571
  lat: 42.194161671428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f5bc1b0b8aad5ec079e51f22da18454096e2f43f8aad5ec056438765d81845409142fe3e88ad5ec0e54526e0d7184540f6c5efb787ad5ec0004d2954dc184540723a24108aad5ec0247f30f0dc18454036f1c4628aad5ec02b1ac638da184540f5bc1b0b8aad5ec079e51f22da184540
  bbox:
  - -122.7115714
  - 42.194088
  - -122.7114086
  - 42.1942425
  index_anchor_offset_m: 4.13
---

# 79002064 — Beach, Baldwin, House

348 Hargadine St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `e072bf81-8067-4afb-9f11-ebed485c037c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002064.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
