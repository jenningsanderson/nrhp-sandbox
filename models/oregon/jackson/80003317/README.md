---
nrhp_ref: '80003317'
nrhp_refs_all:
- '80003317'
name: Coolidge, Orlando, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 137 N. Main St.
gers_id: 7b301a73-9a33-49d1-b1a8-c3d78e9c6302
status: finished
publishable: true
held_reason: null
lon: -122.71739352
lat: 42.199540559999996
eave_height_m: 5.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003317
  review: pipeline/manual-review/80003317-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003317.py
model_file: models/oregon/jackson/models-by-gers/7b301a73-9a33-49d1-b1a8-c3d78e9c6302.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71739352
  lat: 42.199540559999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ad6818e3e8ad5ec0a0e3fe7e8c1945408dfee1f8ebad5ec0b973bc5d8a194540dbccd71bebad5ec0f092ee9d8719454030d7a205e8ad5ec06cc207c089194540ad6818e3e8ad5ec0a0e3fe7e8c194540
  bbox:
  - -122.7175276
  - 42.1994512
  - -122.7172865
  - 42.1996001
  index_anchor_offset_m: 1.99
---

# 80003317 — Coolidge, Orlando, House

137 N. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `7b301a73-9a33-49d1-b1a8-c3d78e9c6302`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003317.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
