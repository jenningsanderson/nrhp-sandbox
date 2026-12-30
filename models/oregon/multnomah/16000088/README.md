---
nrhp_ref: '16000088'
nrhp_refs_all:
- '16000088'
name: Arleta Branch Library
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4420 SE. 64th Ave.
gers_id: fde913b9-ad2d-4add-9f73-509bb456a5f5
status: finished
publishable: true
held_reason: null
lon: -122.59708316363636
lat: 45.49048960909091
eave_height_m: 4.6
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000088
  review: pipeline/manual-review/16000088-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/16000088.py
model_file: models/oregon/multnomah/models-by-gers/fde913b9-ad2d-4add-9f73-509bb456a5f5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59708316363636
  lat: 45.49048960909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000003edbb46334a65ec06506e055c5be46404afc9b6134a65ec047713381c7be46403e7cf4e134a65ec0db300a82c7be4640803d70df34a65ec0637e6e68cabe464091e744cc36a65ec0b67cc96bcabe4640fc276ecb36a65ec074fdcc6acbbe4640b341261939a65ec05cbbfe6ecbbe46407280aa1b39a65ec0dba09ba2c8be4640e3aeb9fe38a65ec046e1c4a1c8be46406c4da90139a65ec03682435ec5be46403edbb46334a65ec06506e055c5be4640
  bbox:
  - -122.5972356
  - 45.4903972
  - -122.5969471
  - 45.4905833
  index_anchor_offset_m: 1.85
---

# 16000088 — Arleta Branch Library

4420 SE. 64th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fde913b9-ad2d-4add-9f73-509bb456a5f5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000088.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cupola position approximated at main-ridge centre-west; portico balustrade simplified
- Render1: cupola squat/dark, portico lost under hip roof - cupola raised/whitened, ridge lowered, portico enlarged

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)
