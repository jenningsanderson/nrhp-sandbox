---
nrhp_ref: '81000505'
nrhp_refs_all:
- '81000505'
name: Bush and Brey Block and Annex
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 179--197 Commercial St., NE
gers_id: 1070f3dd-950e-4171-aed2-61a3d3310951
status: finished
publishable: true
held_reason: null
lon: -123.0404159375
lat: 44.941375
eave_height_m: 8.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000505
  review: pipeline/manual-review/81000505-REVIEW.md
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
source_script: pipeline/manual/81000505.py
model_file: models/oregon/marion/models-by-gers/1070f3dd-950e-4171-aed2-61a3d3310951.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.0404159375
  lat: 44.941375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000008000000c792832392c25ec0e8ba95ca807846404d1c2f9397c25ec0c9dd3186837846403592a92798c25ec05385f53581784640762277c798c25ec00d8343b97e78464082e49d4399c25ec008fa55ca7c78464035c3578597c25ec0cd295cea7b78464031fb86d393c25ec0bc96900f7a784640c792832392c25ec0e8ba95ca80784640
  bbox:
  - -123.0406045
  - 44.941225
  - -123.0401696
  - 44.9415138
  index_anchor_offset_m: 4.34
---

# 81000505 — Bush and Brey Block and Annex

179--197 Commercial St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `1070f3dd-950e-4171-aed2-61a3d3310951`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000505.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
