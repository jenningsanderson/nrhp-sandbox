---
nrhp_ref: '85000290'
nrhp_refs_all:
- '85000290'
name: Fairbanks, J. Leo, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 316 NW 32nd
gers_id: 2547f853-4f66-4392-81e8-872f1534e476
status: finished
publishable: true
held_reason: null
lon: -123.28707198800001
lat: 44.571136656
eave_height_m: 4.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000290
  review: pipeline/manual-review/85000290-REVIEW.md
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
source_script: pipeline/manual/85000290.py
model_file: models/oregon/benton/models-by-gers/2547f853-4f66-4392-81e8-872f1534e476.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.28707198800001
  lat: 44.571136656
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000019000000110e07535ed25ec00b1060ec18494640c42ba4575ed25ec0ffbdca90194946404de438a65dd25ec064f9049a194946408fbcbdb55dd25ec02118acdd1b49464076604a6e5ed25ec0935dc4d21b494640297ee7725ed25ec0b08adc781c49464082f45ec65ed25ec0330dd4731c4946400b934ec95ed25ec0df98afdc1c494640f35080cd5ed25ec009d0a56e1d49464040ff983160d25ec0aa995a5b1d494640ed003e2e60d25ec0f7da7dd81c4946406479573d60d25ec0621ba7d71c4946409919ec3c60d25ec0866753bf1c494640dbda673a60d25ec092150d631c49464016c5066660d25ec0d4d688601c4946402e07d56160d25ec09e67a2be1b494640abc9f89c60d25ec04b6947bb1b49464069f1738d60d25ec08240c28b19494640e729615c60d25ec0407f468e19494640340cc45760d25ec03b94fce31849464046915acd5fd25ec0765089eb184946401c12adcb5fd25ec0b2b0f1aa184946401de736e15ed25ec0ffa95db8184946407c0679e25ed25ec0d053d3e418494640110e07535ed25ec00b1060ec18494640
  bbox:
  - -123.2871468
  - 44.5710653
  - -123.2869659
  - 44.5712107
  index_anchor_offset_m: 1.69
---

# 85000290 — Fairbanks, J. Leo, House

316 NW 32nd, Corvallis, Benton County, Oregon.

Status **finished**. GERS `2547f853-4f66-4392-81e8-872f1534e476`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000290.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
