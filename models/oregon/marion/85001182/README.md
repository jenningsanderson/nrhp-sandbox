---
nrhp_ref: '85001182'
nrhp_refs_all:
- '85001182'
name: Calvary Lutheran Church & Parsonage
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 314 Jersey St.
gers_id: 16d7590b-e83d-4524-ac05-46a9e88adfc1
status: finished
publishable: true
held_reason: null
lon: -122.78041298000001
lat: 45.00452106
eave_height_m: 5.8
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001182
  review: pipeline/manual-review/85001182-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 9.4x17.5m = church incl porch/steeple (26x52ft=7.9x15.8m nave); parsonage
    excluded from GERS footprint
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85001182.py
model_file: models/oregon/marion/models-by-gers/16d7590b-e83d-4524-ac05-46a9e88adfc1.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.78041298000001
  lat: 45.00452106
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fa25e2adf3b15ec013ae916e958046405b0641ecf1b15ec01bf33ae290804640c1029832f0b15ec0bb88a5379280464096c2cdf3f1b15ec0b343fcc396804640fa25e2adf3b15ec013ae916e95804640
  bbox:
  - -122.780498
  - 45.0044215
  - -122.7802855
  - 45.004601
  index_anchor_offset_m: 1.99
---

# 85001182 — Calvary Lutheran Church & Parsonage

314 Jersey St., Silverton, Marion County, Oregon.

Status **finished**. GERS `16d7590b-e83d-4524-ac05-46a9e88adfc1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001182.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 9.4x17.5m = church incl porch/steeple (26x52ft=7.9x15.8m nave); parsonage excluded from GERS footprint

## Gaps

- Render1 fix: AZ to front/steeple elevation (was rear); jigsawn steeple panels/tracery/vergeboard simplified; steeple multi-gable projections simplified to pyramid spire
- 1926 parsonage (contributing, west) and pastor study are separate buildings not in this footprint, not modeled

## Judge / review summary

independentReview: recorded (separate agent)
