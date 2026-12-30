---
nrhp_ref: '86002843'
nrhp_refs_all:
- '86002843'
name: Schuster, Charles L., House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 228 N.W. Twenty-eighth
gers_id: 95e82ad7-32a7-4960-ac78-c7e5de2716a7
status: finished
publishable: true
held_reason: null
lon: -123.28287504444444
lat: 44.570298844444444
eave_height_m: 3.6
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002843.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002843.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002843
  review: pipeline/manual-review/86002843-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002843.py
model_file: models/oregon/benton/models-by-gers/95e82ad7-32a7-4960-ac78-c7e5de2716a7.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.28287504444444
  lat: 44.570298844444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000a05c099318d25ec0017c0107fe484640cadbb69418d25ec0a039460d01494640ec1bf3951bd25ec04d3beb0901494640ec1bf3951bd25ec01299034e004946409862b3c81bd25ec07dd92c4d00494640ce0248c81bd25ec0a7727f9aff484640c29c45941bd25ec0a7727f9aff4846402ddd6e931bd25ec0ae7da603fe484640a05c099318d25ec0017c0107fe484640
  bbox:
  - -123.2829458
  - 44.5702519
  - -123.2827499
  - 44.5703446
  index_anchor_offset_m: 3.63
---

# 86002843 — Schuster, Charles L., House

228 N.W. Twenty-eighth, Corvallis, Benton County, Oregon.

Status **finished**. GERS `95e82ad7-32a7-4960-ac78-c7e5de2716a7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002843.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
