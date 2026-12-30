---
nrhp_ref: '100001033'
nrhp_refs_all:
- '100001033'
name: Huntley Project Office
state: montana
county: Yellowstone
county_slug: yellowstone
city: Ballantine
address: 2291 2nd St. W.
gers_id: 832320c4-b978-4e83-942d-b71cfe270a11
status: finished
publishable: true
held_reason: null
lon: -108.14494278571429
lat: 45.950045671428576
eave_height_m: 3.57
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001033
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: ML footprint 13.71x7.35m (45x24ft) matches plan 45ft total length but depth is less
    than documented 28ft main depth, and text 36ft main length + 17ft east block would total 53ft; model
    follows footprint, conflict flagged.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100001033.py
model_file: models/montana/yellowstone/models-by-gers/832320c4-b978-4e83-942d-b71cfe270a11.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.14494278571429
  lat: 45.950045671428576
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000000be3b89d47095bc0aba22e089bf9464041834d9d47095bc06a9f330e9af94640b935e9b644095bc028deb7109af946404ef5bfb744095bc009490b3c9cf94640ed56e07547095bc04b0a87399cf9464023f7747547095bc0aba22e089bf946400be3b89d47095bc0aba22e089bf94640
  bbox:
  - -108.1449961
  - 45.9500139
  - -108.144819
  - 45.9500804
  index_anchor_offset_m: 3.58
---

# 100001033 — Huntley Project Office

2291 2nd St. W., Ballantine, Yellowstone County, Montana.

Status **finished**. GERS `832320c4-b978-4e83-942d-b71cfe270a11`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001033.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular wood frame hipped roof single-story building
- screened cutaway porch that is slightly over half the width of the building at the south end of the façade
- Drop siding clads the façade exterior
- north wall is nearly symmetrical with four window openings
- entire building is covered with ribbed green steel roofing
- roof displays extended eaves with exposed rafters

## Footprint mismatch

ML footprint 13.71x7.35m (45x24ft) matches plan 45ft total length but depth is less than documented 28ft main depth, and text 36ft main length + 17ft east block would total 53ft; model follows footprint, conflict flagged.

## Gaps

- Separate Photos PDF fetch returned a 1965-byte PNG placeholder; photos viewed embedded in Text PDF pp.28-32 plus plan p.25.
- Dimension conflict: text main 36ft E-W x 28ft N-S vs plan labels 36'/17'/23'/45' total and ML footprint 45x24ft; model follows footprint/plan total with main ~28ft + east block 17ft, depth scaled to footprint.
- Sign lettering represented by plain panels only.
- Porch interior door/window behind screens simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
