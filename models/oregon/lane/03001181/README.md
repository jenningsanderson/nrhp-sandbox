---
nrhp_ref: 03001181
nrhp_refs_all:
- 03001181
name: Ball, Abraham and Phoebe, House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1312 Lincoln St.
gers_id: f31bdac0-dff6-4904-8f54-5a41d98dfa0a
status: finished
publishable: true
held_reason: null
lon: -123.09735014285715
lat: 44.04533071428572
eave_height_m: 4.45
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001181
  review: pipeline/manual-review/03001181-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/03001181.py
model_file: models/oregon/lane/models-by-gers/f31bdac0-dff6-4904-8f54-5a41d98dfa0a.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09735014285715
  lat: 44.04533071428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f3ae7ac03cc65ec0c26c020ccb05464066be839f38c65ec0035c902dcb0546401ff818ac38c65ec042af3f89cf054640dcba9ba73ac65ec0a2b77878cf054640f4fc69a33ac65ec08a8f4fc8ce054640abe80fcd3cc65ec0ea9788b7ce054640f3ae7ac03cc65ec0c26c020ccb054640
  bbox:
  - -123.097461
  - 44.045259
  - -123.097206
  - 44.045396
  index_anchor_offset_m: 2.02
---

# 03001181 — Ball, Abraham and Phoebe, House

1312 Lincoln St., Eugene, Lane County, Oregon.

Status **finished**. GERS `f31bdac0-dff6-4904-8f54-5a41d98dfa0a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001181.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Render1: roof read too shallow/long, dormers/chimney oversized, porch piers too white - steepened ridge, shrank dormers/chimneys/piers, view to east front. Footprint includes porch: main block inset west of east porch strip and south of north porch strip, rooted in footprint notch; garage is separate contributing building outside footprint, not modelled
- Text says fronts west yet porch/entrance east - followed porch-east text+photos; dormer exact positions irregular per text, approximated from photos

## Judge / review summary

independentReview: recorded (separate agent)
