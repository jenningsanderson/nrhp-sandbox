---
nrhp_ref: '93000024'
nrhp_refs_all:
- '93000024'
name: Olsen and Weygandt Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1421--1441 NE. Broadway
gers_id: f95fb311-fbf9-4d7f-b56b-02d8925fe569
status: finished
publishable: true
held_reason: null
lon: -122.6507429125
lat: 45.535283125
eave_height_m: 5.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000024
  review: pipeline/manual-review/93000024-REVIEW.md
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
source_script: pipeline/manual/93000024.py
model_file: models/oregon/multnomah/models-by-gers/f95fb311-fbf9-4d7f-b56b-02d8925fe569.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6507429125
  lat: 45.535283125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000d01731a2a3a95ec053cdaca580c44640d61c2098a3a95ec09d1eca0688c4464088aa4ebda4a95ec0f01c250a88c44640f8e92e3fa6a95ec0431b800d88c44640c7287403aaa95ec0d2d5671888c4464056e35b0eaaa95ec0eeab17e87fc4464011a8fe41a4a95ec0e27327d87fc44640d01731a2a3a95ec053cdaca580c44640
  bbox:
  - -122.6510044
  - 45.5351515
  - -122.65061
  - 45.5354033
  index_anchor_offset_m: 5.04
---

# 93000024 — Olsen and Weygandt Building

1421--1441 NE. Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `f95fb311-fbf9-4d7f-b56b-02d8925fe569`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000024.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
