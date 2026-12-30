---
nrhp_ref: '85003474'
nrhp_refs_all:
- '85003474'
name: Franklin Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1337 S.W. Washington St.
gers_id: cedbe401-768a-47f6-a2be-de69fcd210e2
status: finished
publishable: true
held_reason: null
lon: -122.68494873333333
lat: 45.52252733333333
eave_height_m: 13.0
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003474
  review: pipeline/manual-review/85003474-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 904m2 quarter-block w/ stepped E lightwell edge; matches text
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85003474.py
model_file: models/oregon/multnomah/models-by-gers/cedbe401-768a-47f6-a2be-de69fcd210e2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68494873333333
  lat: 45.52252733333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000002000000090000002eb94038d5ab5ec0e15520c4dfc24640d4111b87d5ab5ec05e013beddfc2464034c1cb67d4ab5ec0c7a58526e4c246408e68f118d4ab5ec04afa6afde3c246401161b2a7d3ab5ec037e565a8e5c246400816d1c0d9ab5ec02acf17d6e8c24640d1555f02dcab5ec075cd3f55e0c24640a400ace9d5ab5ec083e38d27ddc246402eb94038d5ab5ec0e15520c4dfc2464005000000f726e19dd7ab5ec05bc1806fe4c24640e548c219d7ab5ec0af63b72ae4c24640eb4a15d6d7ab5ec0d4450a65e1c24640fc28345ad8ab5ec081a3d3a9e1c24640f726e19dd7ab5ec05bc1806fe4c24640
  bbox:
  - -122.6853033
  - 45.5223741
  - -122.6847934
  - 45.5227306
  index_anchor_offset_m: 16.79
---

# 85003474 — Franklin Hotel

1337 S.W. Washington St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cedbe401-768a-47f6-a2be-de69fcd210e2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003474.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 904m2 quarter-block w/ stepped E lightwell edge; matches text

## Gaps

- 5th rear story not stepped (footprint single polygon); bracket pairs/awnings simplified

## Judge / review summary

independentReview: recorded (separate agent)
