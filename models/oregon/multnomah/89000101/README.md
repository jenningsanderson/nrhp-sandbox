---
nrhp_ref: '89000101'
nrhp_refs_all:
- '89000101'
name: Wallace, John M., Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3645--55 SE Yamhill
gers_id: 35cd5ed8-0234-4210-a683-92334d6a5117
status: finished
publishable: true
held_reason: null
lon: -122.62608013333335
lat: 45.515910544444445
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000101
  review: pipeline/manual-review/89000101-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000101.py
model_file: models/oregon/multnomah/models-by-gers/35cd5ed8-0234-4210-a683-92334d6a5117.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62608013333335
  lat: 45.515910544444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000682e26ec11a85ec060b58d9a0ac24640c042418413a85ec01ef4119d0ac2464014419c8713a85ec062516c6006c24640a538a2d60fa85ec0bb54b65906c24640513a47d30fa85ec0015130630ac246400352ac6411a85ec0bf8fb4650ac246409811836511a85ec0664aeb6f09c24640c74d68ed11a85ec0fb09c27009c24640682e26ec11a85ec060b58d9a0ac24640
  bbox:
  - -122.626192
  - 45.5158188
  - -122.6259659
  - 45.5159489
  index_anchor_offset_m: 4.89
---

# 89000101 — Wallace, John M., Fourplex

3645--55 SE Yamhill, Portland, Multnomah County, Oregon.

Status **finished**. GERS `35cd5ed8-0234-4210-a683-92334d6a5117`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000101.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Twin parallel gables simplified single ridge; stepped parapet as crest blocks
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
