---
nrhp_ref: '89001863'
nrhp_refs_all:
- '89001863'
name: Klamath Falls City Library, Old
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 500 Klamath Ave.
gers_id: 20afedd2-932b-4ac3-a04f-92f0ace42631
status: finished
publishable: true
held_reason: null
lon: -121.7820568888889
lat: 42.22354
eave_height_m: 7.05
total_height_m: 8.02
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001863
  review: pipeline/manual-review/89001863-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89001863.py
model_file: models/oregon/klamath/models-by-gers/20afedd2-932b-4ac3-a04f-92f0ace42631.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.7820568888889
  lat: 42.22354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000dbf813950d725ec0c8cf46ae9b1c45403ae7a7380e725ec00af31e679a1c454083fb010f0c725ec07120240b981c454055dff94509725ec09dd497a59d1c45406a85e97b0d725ec0bf0e9c33a21c4540876a4ab20e725ec0b4c876be9f1c4540dbf813950d725ec097e315889e1c4540a583f57f0e725ec003ce52b29c1c4540dbf813950d725ec0c8cf46ae9b1c4540
  bbox:
  - -121.782147
  - 42.22339
  - -121.781816
  - 42.2237
  index_anchor_offset_m: 6.75
---

# 89001863 — Klamath Falls City Library, Old

500 Klamath Ave., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `20afedd2-932b-4ac3-a04f-92f0ace42631`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001863.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Leaded muntins/keystones simplified; railing only over portico (photo) not full parapet
- Wing-junction entrance placed on NW footprint edge6 per text facing NW

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
