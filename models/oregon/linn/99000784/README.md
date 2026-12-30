---
nrhp_ref: '99000784'
nrhp_refs_all:
- '99000784'
name: Ryan, Michael and Mary, Barn
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 40363 Huntley Rd.
gers_id: b6c31e8a-c006-4c9a-a407-5b0243826419
status: finished
publishable: true
held_reason: null
lon: -122.74182052
lat: 44.751883320000005
eave_height_m: 5.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000784.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000784.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000784
  review: pipeline/manual-review/99000784-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint 350m2 vs 40x80ft upper/forebay plate (297m2); eaves/forebay allowance,
    milkhouse not modelled
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/99000784.py
model_file: models/oregon/linn/models-by-gers/b6c31e8a-c006-4c9a-a407-5b0243826419.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.74182052
  lat: 44.751883320000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d451c4d878af5ec0c132dbba40604640320972ab7baf5ec03eb0e3bf40604640a36593b27baf5ec06676cc2f39604640100e51e078af5ec0e9f8c32a39604640d451c4d878af5ec0c132dbba40604640
  bbox:
  - -122.7419249
  - 44.7517446
  - -122.7417509
  - 44.751976
  index_anchor_offset_m: 2.89
---

# 99000784 — Ryan, Michael and Mary, Barn

40363 Huntley Rd., Scio, Linn County, Oregon.

Status **finished**. GERS `b6c31e8a-c006-4c9a-a407-5b0243826419`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000784.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint 350m2 vs 40x80ft upper/forebay plate (297m2); eaves/forebay allowance, milkhouse not modelled

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
