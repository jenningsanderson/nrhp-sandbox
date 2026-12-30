---
nrhp_ref: '79002044'
nrhp_refs_all:
- '79002044'
name: Milne, James, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 224 Center St.
gers_id: ded9351d-5636-40ee-aac0-65674a997776
status: finished
publishable: true
held_reason: null
lon: -122.60887507777778
lat: 45.35353977777778
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002044.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002044.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002044
  review: pipeline/manual-review/79002044-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79002044.py
model_file: models/oregon/clackamas/models-by-gers/ded9351d-5636-40ee-aac0-65674a997776.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60887507777778
  lat: 45.35353977777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000dbcf189cf7a65ec0749bcb683fad4640118a52e7f6a65ec05c25b3d540ad46404098254bf7a65ec062b4d83741ad464040f7e5ccf6a65ec07938263042ad46405d386b4bf8a65ec0a8b68ab443ad464045ab49a6f9a65ec05049e70d41ad464057ee601ff8a65ec0390d51853fad46400adeebfff7a65ec0bceb6cc83fad4640dbcf189cf7a65ec0749bcb683fad4640
  bbox:
  - -122.6089874
  - 45.3534976
  - -122.6088135
  - 45.3536287
  index_anchor_offset_m: 3.56
---

# 79002044 — Milne, James, House

224 Center St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `ded9351d-5636-40ee-aac0-65674a997776`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002044.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
