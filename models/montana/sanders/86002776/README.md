---
nrhp_ref: '86002776'
nrhp_refs_all:
- '86002776'
name: Grandchamp House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 1012 Preston Ave.
gers_id: 421d183d-343d-497d-8cbe-1f19540e9af2
status: finished
publishable: true
held_reason: null
lon: -115.35397484444444
lat: 47.59780122222222
eave_height_m: 3.45
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002776.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002776.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002776
  review: pipeline/manual-review/86002776-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 153m2 incl porches/addition; composed inside envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002776.py
model_file: models/montana/sanders/models-by-gers/421d183d-343d-497d-8cbe-1f19540e9af2.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35397484444444
  lat: 47.59780122222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000090000001631ec30a6d65cc05dc5e23785cc4740695abd1ea7d65cc00f56ad9685cc4740c22ff5f3a6d65cc086b4215a86cc474068ca4e3fa8d65cc0cd32d5dd86cc47409edd1099a8d65cc0803fa14385cc47409e81ec50a8d65cc0270e452685cc4740d307dc04a9d65cc0cfe858ef81cc4740a5ff4014a7d65cc09a4b602981cc47401631ec30a6d65cc05dc5e23785cc4740
  bbox:
  - -115.3540661
  - 47.5976917
  - -115.3538935
  - 47.5978658
  index_anchor_offset_m: 28.91
---

# 86002776 — Grandchamp House

1012 Preston Ave., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `421d183d-343d-497d-8cbe-1f19540e9af2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002776.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 153m2 incl porches/addition; composed inside envelope

## Judge / review summary

independentReview: recorded (separate agent)
