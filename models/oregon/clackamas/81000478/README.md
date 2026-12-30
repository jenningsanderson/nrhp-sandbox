---
nrhp_ref: '81000478'
nrhp_refs_all:
- '81000478'
name: Howard's Gristmill
state: oregon
county: Clackamas
county_slug: clackamas
city: Mulino
address: 26401 S. Hwy. 213
gers_id: e43080a5-e991-4295-bf99-4037cc98c334
status: finished
publishable: true
held_reason: null
lon: -122.58198816666666
lat: 45.22467372222222
eave_height_m: 8.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000478.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000478.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000478
  review: pipeline/manual-review/81000478-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/81000478.py
model_file: models/oregon/clackamas/models-by-gers/e43080a5-e991-4295-bf99-4037cc98c334.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.58198816666666
  lat: 45.22467372222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000a5c97b8b3da55ec0af82ce5ac09c4640284f0fc03ca55ec03612b23dc49c4640c23577f43fa55ec0c56a3d8dc59c464056687b4f40a55ec0a2c8a4d0c39c4640f06b240942a55ec0366ed685c49c46406de690d442a55ec06e1d77a5c09c464087ad34843ea55ec00fbf51e1be9c4640281bc5283ea55ec009e23c9cc09c4640a5c97b8b3da55ec0af82ce5ac09c4640
  bbox:
  - -122.582204
  - 45.2245752
  - -122.5818329
  - 45.2247788
  index_anchor_offset_m: 2.62
---

# 81000478 — Howard's Gristmill

26401 S. Hwy. 213, Mulino, Clackamas County, Oregon.

Status **finished**. GERS `e43080a5-e991-4295-bf99-4037cc98c334`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000478.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
