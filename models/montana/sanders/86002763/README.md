---
nrhp_ref: '86002763'
nrhp_refs_all:
- '86002763'
name: Weber's Store
state: montana
county: Sanders
county_slug: sanders
city: Thompson Falls
address: 510 Main St.
gers_id: 43a3955f-4fee-4e96-b976-1cddea287c7b
status: finished
publishable: true
held_reason: null
lon: -115.34381417272726
lat: 47.59347444545454
eave_height_m: 6.9
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002763.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002763.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002763
  review: pipeline/manual-review/86002763-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Polygon 197m2 complex merges main+addition; split at notch inferred, outer walls
    follow polygon; shed adjacent SE
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002763.py
model_file: models/montana/sanders/models-by-gers/43a3955f-4fee-4e96-b976-1cddea287c7b.gltf
index: models/montana/sanders/index.yaml
anchor:
  lon: -115.34381417272726
  lat: 47.59347444545454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b000000c471851c00d65cc06f78e68af7cb4740a18499b6ffd55cc0c3482f6af7cb474042f2295bffd55cc03f4a3668f9cb47406bb0ba1f01d65cc09200dafbf9cb4740e1b20a9b01d65cc0d557fc4bf7cb474040cc142903d65cc05d972bcdf7cb4740750de9a603d65cc0be350b0ff5cb4740e228d42e01d65cc0b91caf40f4cb4740e8ffb00001d65cc0ca9b0d43f5cb47404d9aab8b00d65cc0a0ee4d1df5cb4740c471851c00d65cc06f78e68af7cb4740
  bbox:
  - -115.3439729
  - 47.5933915
  - -115.3437107
  - 47.5935664
  index_anchor_offset_m: 17.61
---

# 86002763 — Weber's Store

510 Main St., Thompson Falls, Sanders County, Montana.

Status **finished**. GERS `43a3955f-4fee-4e96-b976-1cddea287c7b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002763.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Polygon 197m2 complex merges main+addition; split at notch inferred, outer walls follow polygon; shed adjacent SE

## Gaps

- Footprint polygon merges store+addition; indep review split main/wing at polygon notch (inferred); cold-air shed sited SE as documented, exact spot inferred
- Fleur-de-lys fretwork as plain band; palette tan from text

## Judge / review summary

independentReview: recorded (separate agent)
