---
nrhp_ref: '89000097'
nrhp_refs_all:
- '89000097'
name: Deere, John, Plow Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 215 SE Morrison
gers_id: a53811e9-46ab-4312-a6c5-5b23fd878f40
status: finished
publishable: true
held_reason: null
lon: -122.66345745714285
lat: 45.51759632857143
eave_height_m: 26.0
total_height_m: 27.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000097
  review: pipeline/manual-review/89000097-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000097.py
model_file: models/oregon/multnomah/models-by-gers/a53811e9-46ab-4312-a6c5-5b23fd878f40.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66345745714285
  lat: 45.51759632857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000045d95bca79aa5ec08af6c2ae37c246400cf0935973aa5ec0ba7a5fa637c24640fbb2b45373aa5ec00ffe34a440c24640e975d54d73aa5ec04cb5053a49c246401e166a4d73aa5ec0cec133a149c24640215f9dbe79aa5ec09f3d97a949c2464045d95bca79aa5ec08af6c2ae37c24640
  bbox:
  - -122.6636835
  - 45.5173233
  - -122.6632875
  - 45.517873
  index_anchor_offset_m: 14.79
---

# 89000097 — Deere, John, Plow Company Building

215 SE Morrison, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a53811e9-46ab-4312-a6c5-5b23fd878f40`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
