---
nrhp_ref: '86002778'
nrhp_refs_all:
- '86002778'
name: House at 112 Park Street
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 112 Park St.
gers_id: 62d01dec-72f1-4b6d-9229-b51b16fccadf
status: finished
publishable: true
held_reason: null
lon: -115.35296195999999
lat: 47.59732244
eave_height_m: 3.5
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002778.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002778.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002778
  review: pipeline/manual-review/86002778-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 15.4x10.6m rotated rectangle incl. porch; composed within envelope
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002778.py
model_file: models/montana/sanders/models-by-gers/62d01dec-72f1-4b6d-9229-b51b16fccadf.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35296195999999
  lat: 47.59732244
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-tierc-batchc/phase1.json
  footprint_wkb_hex: 01030000000100000005000000fbb0dea895d65cc0c922a87576cc47408934e0e297d65cc004f3a15577cc47408e7b4ed598d65cc007616ef772cc47403698e19a96d65cc037d19d1672cc4740fbb0dea895d65cc0c922a87576cc4740
  bbox:
  - -115.3530782
  - 47.5972317
  - -115.3528845
  - 47.5973918
  index_anchor_offset_m: 8.95
---

# 86002778 — House at 112 Park Street

112 Park St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `62d01dec-72f1-4b6d-9229-b51b16fccadf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002778.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 15.4x10.6m rotated rectangle incl. porch; composed within envelope

## Gaps

- Palette inferred from B&W (dark siding in photo)
- Battered porch columns/lattice simplified to posts

## Judge / review summary

independentReview: recorded (separate agent)
