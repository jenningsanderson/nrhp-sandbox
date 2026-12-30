---
nrhp_ref: '82003747'
nrhp_refs_all:
- '82003747'
name: Bank of Echo Building
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 230 W. Main
gers_id: 8b5ab717-48a2-46db-b2fa-b83c56506ab6
status: finished
publishable: true
held_reason: null
lon: -119.19530336
lat: 45.742173300000005
eave_height_m: 9.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003747.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003747.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003747
  review: pipeline/manual-review/82003747-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003747.py
model_file: models/oregon/umatilla/models-by-gers/8b5ab717-48a2-46db-b2fa-b83c56506ab6.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -119.19530336
  lat: 45.742173300000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000009b8246fa7ecc5dc08206f6f301df46407ced992581cc5dc0ac85a3f501df4640058c892881cc5dc0d84a43e8fbde4640ef80a1fd7ecc5dc0afcb95e6fbde46409b8246fa7ecc5dc08206f6f301df4640
  bbox:
  - -119.1953832
  - 45.7420624
  - -119.1952501
  - 45.7422473
  index_anchor_offset_m: 2.29
---

# 82003747 — Bank of Echo Building

230 W. Main, Echo, Umatilla County, Oregon.

Status **finished**. GERS `8b5ab717-48a2-46db-b2fa-b83c56506ab6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003747.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
