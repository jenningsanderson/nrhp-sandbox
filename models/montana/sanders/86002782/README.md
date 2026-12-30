---
nrhp_ref: '86002782'
nrhp_refs_all:
- '86002782'
name: Rinard House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 210 Jefferson St.
gers_id: 19b00e6d-9ced-42b6-881a-22a69e56d85d
status: finished
publishable: true
held_reason: null
lon: -115.34847978
lat: 47.59714446
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002782
  review: pipeline/manual-review/86002782-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 11x5.5m rectangle fits log clubhouse; porch extends beyond footprint south
    as documented
  gaps_count: 1
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002782.py
model_file: models/montana/sanders/models-by-gers/19b00e6d-9ced-42b6-881a-22a69e56d85d.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.34847978
  lat: 47.59714446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000dcd2b8d4ed65cc00f5e60fb6ecc47403e71a5434cd65cc074571b086ecc4740157fcae74bd65cc0f1ceeb996fcc4740197be5304ed65cc08bd5308d70cc47400dcd2b8d4ed65cc00f5e60fb6ecc4740
  bbox:
  - -115.3485444
  - 47.5971079
  - -115.3483829
  - 47.5971848
  index_anchor_offset_m: 24.86
---

# 86002782 — Rinard House

210 Jefferson St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `19b00e6d-9ced-42b6-881a-22a69e56d85d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002782.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 11x5.5m rectangle fits log clubhouse; porch extends beyond footprint south as documented

## Gaps

- Log chinking/pole railing simplified; palette from B&W

## Judge / review summary

independentReview: recorded (separate agent)
