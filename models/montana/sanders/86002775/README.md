---
nrhp_ref: '86002775'
nrhp_refs_all:
- '86002775'
name: Norby House
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 13 Pond St.
gers_id: ec0c1f0f-e6c1-4da3-a8de-3154a24efb5b
status: finished
publishable: true
held_reason: null
lon: -115.35594262
lat: 47.59673922
eave_height_m: 3.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002775
  review: pipeline/manual-review/86002775-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 16.7x10m incl. east porch; main+porch composed within
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002775.py
model_file: models/montana/sanders/models-by-gers/ec0c1f0f-e6c1-4da3-a8de-3154a24efb5b.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.35594262
  lat: 47.59673922
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000dca96f4fc6d65cc01546692563cc4740f29716f5c9d65cc0d989dc1d63cc47409f99bbf1c9d65cc0dbc35e2860cc474089ab144cc6d65cc01680eb2f60cc4740dca96f4fc6d65cc01546692563cc4740
  bbox:
  - -115.3560765
  - 47.5966845
  - -115.3558531
  - 47.5967757
  index_anchor_offset_m: 19.16
---

# 86002775 — Norby House

13 Pond St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `ec0c1f0f-e6c1-4da3-a8de-3154a24efb5b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002775.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 16.7x10m incl. east porch; main+porch composed within

## Gaps

- Palette inferred from B&W
- Cames/beveled glass simplified; west garage/shed (separate) omitted

## Judge / review summary

independentReview: recorded (separate agent)
