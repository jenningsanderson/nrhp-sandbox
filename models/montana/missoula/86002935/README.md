---
nrhp_ref: '86002935'
nrhp_refs_all:
- '86002935'
name: Paxson, Edgar, House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 611 Stephens Ave.
gers_id: bfa76b05-5d2f-4f7e-b67e-cbb4a218df14
status: finished
publishable: true
held_reason: null
lon: -114.00751500000001
lat: 46.8608122
eave_height_m: 6.78
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002935.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002935.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002935
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture/OSM footprint 9.3x12.9m used as-is; porch, SW bay and west lean-to
    project beyond it per text/photos, and internal main/addition split is interpretive.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002935.py
model_file: models/montana/missoula/models-by-gers/bfa76b05-5d2f-4f7e-b67e-cbb4a218df14.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.00751500000001
  lat: 46.8608122
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000006231ea5a7b805cc0f39194f4306e474061fd9fc37c805cc0ee08a7052f6e4740a33a1dc87a805cc060e4654d2c6e4740a46e675f79805cc0656d533c2e6e47406231ea5a7b805cc0f39194f4306e4740
  bbox:
  - -114.007615
  - 46.860727
  - -114.007408
  - 46.860869
  index_anchor_offset_m: 1.59
---

# 86002935 — Paxson, Edgar, House

611 Stephens Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `bfa76b05-5d2f-4f7e-b67e-cbb4a218df14`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002935.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2 story, wood frame, vernacular building
- main (southeast) facade features a central door flanked by 1/1 double hung windows and a large cottage window
- one story, pedimented, hipped porch supported by six square, wooden posts
- southwest elevation has a three-sided, square bay window with three fixed windows with transoms
- one story lean-to addition attached to the west corner
- one story, hip roofed addition wraps around the north and northwest (rear) sides

## Footprint mismatch

Minor: Overture/OSM footprint 9.3x12.9m used as-is; porch, SW bay and west lean-to project beyond it per text/photos, and internal main/addition split is interpretive.

## Gaps

- Heights by photo proportion (eave 3.55m, ridge 7.3m, front dormer peak 7.9m); ML 6.78/10.35m rejected as too tall for 1-1/2 story
- Siding color unknown from B/W photos; muted grey-green used
- Dormer cheeks/roof merges simplified and chunky in side views
- Main/addition/lean-to split inside footprint is interpretation of text+photos; garage (contributing, NW) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
