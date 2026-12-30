---
nrhp_ref: '93001499'
nrhp_refs_all:
- '93001499'
name: Gotter Hotel
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 301 W. Main St.
gers_id: 83ccb336-2463-4f1d-93f2-2da6a44c88a6
status: finished
publishable: true
held_reason: null
lon: -117.28044554
lat: 45.425722719999996
eave_height_m: 11.2
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001499.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001499.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001499
  review: pipeline/manual-review/93001499-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 18.8x16.5m/313m2 vs 60x110ft lot; building depth approx, frontages correct
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001499.py
model_file: models/oregon/wallowa/models-by-gers/83ccb336-2463-4f1d-93f2-2da6a44c88a6.gltf
index: models/oregon/wallowa/index.yaml
anchor:
  lon: -117.28044554
  lat: 45.425722719999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000083aa2c65f4515dc0309ba50980b64640b94ac164f4515dc02c4c3a257bb64640af21dd74f0515dc0c10b11267bb6464079814875f0515dc0c45a7c0a80b6464083aa2c65f4515dc0309ba50980b64640
  bbox:
  - -117.2805417
  - 45.4256331
  - -117.2803013
  - 45.4257825
  index_anchor_offset_m: 2.5
---

# 93001499 — Gotter Hotel

301 W. Main St., Enterprise, Wallowa County, Oregon.

Status **finished**. GERS `83ccb336-2463-4f1d-93f2-2da6a44c88a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001499.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 18.8x16.5m/313m2 vs 60x110ft lot; building depth approx, frontages correct

## Gaps

- 1-story kitchen addition on alley (N) inside footprint, not separate mass

## Judge / review summary

independentReview: recorded (separate agent)
