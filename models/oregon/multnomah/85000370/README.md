---
nrhp_ref: '85000370'
nrhp_refs_all:
- '85000370'
name: Seward Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 611 SW 10th Ave.
gers_id: 6f66fe8c-a4c0-48dd-ae2f-d0100e12b925
status: finished
publishable: true
held_reason: null
lon: -122.68214486
lat: 45.5205827
eave_height_m: 20.5
total_height_m: 22.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000370
  review: pipeline/manual-review/85000370-REVIEW.md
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
source_script: pipeline/manual/85000370.py
model_file: models/oregon/multnomah/models-by-gers/6f66fe8c-a4c0-48dd-ae2f-d0100e12b925.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68214486
  lat: 45.5205827
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c3abf6faa4ab5ec0acdff192a4c246402c781be5aaab5ec08c8cc4baa7c2464007f5882cadab5ec06745d4449fc2464051460147a7ab5ec045d7851f9cc24640c3abf6faa4ab5ec0acdff192a4c24640
  bbox:
  - -122.6824447
  - 45.5203895
  - -122.6819446
  - 45.5207437
  index_anchor_offset_m: 4.29
---

# 85000370 — Seward Hotel

611 SW 10th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6f66fe8c-a4c0-48dd-ae2f-d0100e12b925`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000370.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- U-shaped upper plan/light court not in solid Overture footprint -- modelled solid, labelled
- Fire escape and Knighton logo ornament simplified to columns/cartouches

## Judge / review summary

independentReview: recorded (separate agent)
