---
nrhp_ref: '91000726'
nrhp_refs_all:
- '91000726'
name: Bitter Root Cooperative Creamery
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 3730 Eastside Hwy.
gers_id: 2c14e7ea-e664-4262-8f99-53ffcf9c7848
status: finished
publishable: true
held_reason: null
lon: -114.08208451428571
lat: 46.512350285714284
eave_height_m: 4.85
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000726
  review: pipeline/manual-review/91000726-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 961m2 is whole merged complex (1911+connector+1920+sheds), not single
    building; composed as 3 parts inside envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000726.py
model_file: models/montana/ravalli/models-by-gers/2c14e7ea-e664-4262-8f99-53ffcf9c7848.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08208451428571
  lat: 46.512350285714284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000700000015ad37c53e855cc01ec6a4bf974147406b08331246855cc0e8f46162984147405339927046855cc0d474875e9041474004594fad3e855cc0104bb9b18f414740da9486753e855cc0552d8e6f94414740d419ceeb3e855cc0e4e7757a9441474015ad37c53e855cc01ec6a4bf97414740
  bbox:
  - -114.0824243
  - 46.5121977
  - -114.0819372
  - 46.5124629
  index_anchor_offset_m: 40.16
---

# 91000726 — Bitter Root Cooperative Creamery

3730 Eastside Hwy., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `2c14e7ea-e664-4262-8f99-53ffcf9c7848`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000726.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 961m2 is whole merged complex (1911+connector+1920+sheds), not single building; composed as 3 parts inside envelope

## Judge / review summary

independentReview: recorded (separate agent)
