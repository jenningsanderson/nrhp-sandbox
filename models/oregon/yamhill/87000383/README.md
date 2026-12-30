---
nrhp_ref: '87000383'
nrhp_refs_all:
- '87000383'
name: Londershausen House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 402 Main St.
gers_id: dc3a7c6d-95c8-41d3-a17e-d8337efc027a
status: finished
publishable: true
held_reason: null
lon: -123.07779008
lat: 45.220455900000005
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000383
  review: pipeline/manual-review/87000383-REVIEW.md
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
source_script: pipeline/manual/87000383.py
model_file: models/oregon/yamhill/models-by-gers/dc3a7c6d-95c8-41d3-a17e-d8337efc027a.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07779008
  lat: 45.220455900000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000afffdf7dfac45ec047718e3a3a9c464025fcf785fcc45ec0c0098508389c4640fdf84b8bfac45ec092d90f67349c464087fc3383f8c45ec0ae00f099369c4640afffdf7dfac45ec047718e3a3a9c4640
  bbox:
  - -123.0779128
  - 45.2203492
  - -123.077668
  - 45.220527
  index_anchor_offset_m: 1.97
---

# 87000383 — Londershausen House

402 Main St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `dc3a7c6d-95c8-41d3-a17e-d8337efc027a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000383.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 190m2 rotated square vs 34x36ft (114m2) house; includes porch/adjacent extent, modelled on footprint
- Unseen elevations undocumented

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
