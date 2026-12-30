---
nrhp_ref: '80003371'
nrhp_refs_all:
- '80003371'
name: New Logus Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 523--535 SE Grand Ave.
gers_id: 42439a0a-9a52-40a1-aef8-3cc27b220cb1
status: finished
publishable: true
held_reason: null
lon: -122.66114035
lat: 45.5188803
eave_height_m: 13.5
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003371
  review: pipeline/manual-review/80003371-REVIEW.md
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
source_script: pipeline/manual/80003371.py
model_file: models/oregon/multnomah/models-by-gers/42439a0a-9a52-40a1-aef8-3cc27b220cb1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66114035
  lat: 45.5188803
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000035ca9f1452aa5ec04c88b9a46ac2464071862c1c52aa5ec0e9ba4b3d66c246409874ef3c4caa5ec08a84002a66c24640eb5b412e4caa5ec0a34b49206fc24640fa0d130d52aa5ec0038294336fc2464035ca9f1452aa5ec04c88b9a46ac24640
  bbox:
  - -122.6612616
  - 45.5187428
  - -122.6608997
  - 45.5190186
  index_anchor_offset_m: 8.84
---

# 80003371 — New Logus Block

523--535 SE Grand Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `42439a0a-9a52-40a1-aef8-3cc27b220cb1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003371.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
