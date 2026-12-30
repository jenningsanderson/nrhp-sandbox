---
nrhp_ref: '100001276'
nrhp_refs_all:
- '100001276'
name: Pine Grove Community House
state: oregon
county: Tillamook
county_slug: tillamook
city: Manzanita
address: 225 Laneda Ave.
gers_id: 2b1cc180-600e-463f-a9c8-46d4813700c2
status: finished
publishable: true
held_reason: null
lon: -123.9365807
lat: 45.718670499999995
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001276
  review: pipeline/manual-review/100001276-REVIEW.md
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
source_script: pipeline/manual/100001276.py
model_file: models/oregon/tillamook/models-by-gers/2b1cc180-600e-463f-a9c8-46d4813700c2.gltf
index: models/oregon/tillamook/index.yaml
anchor:
  lon: -123.9365807
  lat: 45.718670499999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fc34eecdeffb5ec089a18b3cffdb4640e38a8ba3f2fb5ec089a18b3cffdb4640e38a8ba3f2fb5ec0af2df2a1fadb4640fc34eecdeffb5ec0af2df2a1fadb4640fc34eecdeffb5ec089a18b3cffdb4640
  bbox:
  - -123.9366845
  - 45.7185862
  - -123.9365115
  - 45.7187267
  index_anchor_offset_m: 2.06
---

# 100001276 — Pine Grove Community House

225 Laneda Ave., Manzanita, Tillamook County, Oregon.

Status **finished**. GERS `2b1cc180-600e-463f-a9c8-46d4813700c2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001276.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
