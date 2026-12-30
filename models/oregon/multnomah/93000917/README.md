---
nrhp_ref: '93000917'
nrhp_refs_all:
- '93000917'
name: Long, A. G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1987 SW. Sixteenth Ave.
gers_id: a65c4997-5765-4b44-896d-14db084515c6
status: finished
publishable: true
held_reason: null
lon: -122.6936781
lat: 45.511899944444444
eave_height_m: 6.9
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000917.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000917.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000917
  review: pipeline/manual-review/93000917-REVIEW.md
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
source_script: pipeline/manual/93000917.py
model_file: models/oregon/multnomah/models-by-gers/a65c4997-5765-4b44-896d-14db084515c6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6936781
  lat: 45.511899944444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007f24366964ac5ec063409bc184c1464032b89c0164ac5ec0bb3dad4786c14640a9ff07b364ac5ec0eb4b80ab86c14640c1e5b16664ac5ec0143bbfcd87c1464066d993c066ac5ec0559ade0f89c146405a1135d167ac5ec069cfc02385c1464091a3946b65ac5ec0ecb314da83c146401acf561465ac5ec05792e11d85c146407f24366964ac5ec063409bc184c14640
  bbox:
  - -122.6938365
  - 45.5118363
  - -122.6936039
  - 45.5119953
  index_anchor_offset_m: 3.71
---

# 93000917 — Long, A. G., House

1987 SW. Sixteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a65c4997-5765-4b44-896d-14db084515c6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000917.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 192m2 vs 35x42ft main block 137m2 includes porch/deck extents; modelled on footprint
- Unseen elevations undocumented

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
