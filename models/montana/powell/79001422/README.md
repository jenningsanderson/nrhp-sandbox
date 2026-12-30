---
nrhp_ref: '79001422'
nrhp_refs_all:
- '79001422'
name: Coleman, William E., House
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 500 Missouri Ave.
gers_id: a6dc6bee-5620-4136-8f74-dbd2f8e6d530
status: finished
publishable: true
held_reason: null
lon: -112.73171655555556
lat: 46.39855177777778
eave_height_m: 6.78
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001422
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: ML footprint (18.6x14.2m) merges main block, wraparound verandah and west bay into
    one polygon with no porch/bay separation. Sculpted main block 8.5x16.2m (text foundation 28x55ft =
    8.5x16.8m) inside the polygon, verandah along north+west edges, two-story bay into the west protrusion;
    polygon outline is not a wall line.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001422.py
model_file: models/montana/powell/models-by-gers/a6dc6bee-5620-4136-8f74-dbd2f8e6d530.gltf
index: models/montana/powell/index.yaml
anchor:
  lon: -112.73171655555556
  lat: 46.39855177777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000344b02d4d42e5cc07616bd5301334740ace3f8a1d22e5cc005a3923a013347406bf46a80d22e5cc05070b1a2063347400a9e42aed42e5cc0c1e3dbbb06334740c3d7d7bad42e5cc09e4143ff043347407bf7c77bd52e5cc06fbda6070533474033315d88d52e5cc0ab23473a033347407b116dc7d42e5cc0dba7e33103334740344b02d4d42e5cc07616bd5301334740
  bbox:
  - -112.731783
  - 46.398475
  - -112.731598
  - 46.398643
  index_anchor_offset_m: 2.28
---

# 79001422 — Coleman, William E., House

500 Missouri Ave., Deer Lodge, Powell County, Montana.

Status **finished**. GERS `a6dc6bee-5620-4136-8f74-dbd2f8e6d530`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001422.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- detached 2-1/2 story Queen Anne structure with a steeply pitched gable roof [OCR]
- single story projecting verandah that wraps around the north and side of the house [OCR]
- two story bay capped by a predominant pedimented gable [OCR]
- two large brick pilastered chimneys placed diagonally across from each other on either side of the roof ridge [OCR]
- colors predominantly the tan of the Roman brick and reddish-brown of the shingles and wood trim [OCR]
- superstructure rests on a 55 x 28 foot foundation [OCR]

## Footprint mismatch

ML footprint (18.6x14.2m) merges main block, wraparound verandah and west bay into one polygon with no porch/bay separation. Sculpted main block 8.5x16.2m (text foundation 28x55ft = 8.5x16.8m) inside the polygon, verandah along north+west edges, two-story bay into the west protrusion; polygon outline is not a wall line.

## Gaps

- Section 7 OCR is degraded; quotes marked [OCR], readings cross-checked against photos.
- East/south elevations inferred; enclosed south stair addition simplified; spindle/fan ornament approximated.
- Heights inferred from stories/photo proportions.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
