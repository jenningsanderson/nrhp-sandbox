---
nrhp_ref: '91000060'
nrhp_refs_all:
- '91000060'
name: Fawk, Henry, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 310 Lincoln St. S.
gers_id: 576be188-8e5f-4dcd-8e62-3251de379ee1
status: finished
publishable: true
held_reason: null
lon: -123.04760080000001
lat: 44.9250956
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000060
  review: pipeline/manual-review/91000060-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000060.py
model_file: models/oregon/marion/models-by-gers/576be188-8e5f-4dcd-8e62-3251de379ee1.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04760080000001
  lat: 44.9250956
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fa2b64ae0cc35ec012d89c8367764640369204e10ac35ec0d1e80e62677646403c69e1b20ac35ec06953758f6c764640e8c072840cc35ec0ab4203b16c764640fa2b64ae0cc35ec012d89c8367764640
  bbox:
  - -123.047649
  - 44.92503
  - -123.047528
  - 44.925192
  index_anchor_offset_m: 1.95
---

# 91000060 — Fawk, Henry, House

310 Lincoln St. S., Salem, Marion County, Oregon.

Status **finished**. GERS `576be188-8e5f-4dcd-8e62-3251de379ee1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000060.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
