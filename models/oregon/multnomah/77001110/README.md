---
nrhp_ref: '77001110'
nrhp_refs_all:
- '77001110'
name: Concord Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 208 SW Stark St.
gers_id: a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1
status: finished
publishable: true
held_reason: null
lon: -122.6738337
lat: 45.519923516666665
eave_height_m: 21.0
total_height_m: 21.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001110
  review: pipeline/manual-review/77001110-REVIEW.md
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
source_script: pipeline/manual/77001110.py
model_file: models/oregon/multnomah/models-by-gers/a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6738337
  lat: 45.519923516666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000c11da8531eab5ec0d1a11d8189c24640390f27301dab5ec0f984ecbc8dc246408489f5fc1fab5ec02e0840378fc246409b632fca22ab5ec0f74a6ab290c246402372b0ed23ab5ec0d0679b768cc24640c11da8531eab5ec0d1a11d8189c24640
  bbox:
  - -122.6740679
  - 45.5198213
  - -122.6736565
  - 45.5200408
  index_anchor_offset_m: 2.37
---

# 77001110 — Concord Building

208 SW Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001110.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
