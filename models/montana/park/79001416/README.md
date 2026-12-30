---
nrhp_ref: '79001416'
nrhp_refs_all:
- '79001416'
name: Krohne Spring House
state: montana
county: Park
county_slug: park
city: Livingston
address: 329 S. H St.
gers_id: 756e0bbd-67ad-4da0-ab26-c3782a971351
status: finished
publishable: true
held_reason: null
lon: -110.54864036666667
lat: 45.66305072222222
eave_height_m: 4.16
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001416
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon 26.7x17.1m irregular is the whole clapboard house + spring
    house complex merged. Only the ~5.6m square spring house sculpted, placed in NW portion (Photo p.1
    looking east puts stone block north/west of wing); rest of polygon empty. Position approximate.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001416.py
model_file: models/montana/park/models-by-gers/756e0bbd-67ad-4da0-ab26-c3782a971351.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.54864036666667
  lat: 45.66305072222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000900000099ad06721aa35bc0d6517a4bded44640b045c1421ca35bc04bbe2374e1d4464062180b9e1da35bc01c40bfefdfd44640387fb8501ea35bc0f863a428e1d446401960d50f20a35bc046d9113ddfd446403291d26c1ea35bc024c7e75fdcd4464051dec7d11ca35bc0231dd434ded44640ce305aec1ba35bc024230ca8dcd4464099ad06721aa35bc0d6517a4bded44640
  bbox:
  - -110.5488319
  - 45.6629753
  - -110.5484891
  - 45.6631303
  index_anchor_offset_m: 1.59
---

# 79001416 — Krohne Spring House

329 S. H St., Livingston, Park County, Montana.

Status **finished**. GERS `756e0bbd-67ad-4da0-ab26-c3782a971351`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001416.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- stone milk house is a two-level structure, square in plan
- constructed of mostly squared, random laid sandstone blocks
- One small window faces west
- hip-roof is topped by a square, louvered ventilator
- On the east, a wooden structure shelters the stair to the cool basement
- unprotected outside stair leads to the upper level

## Footprint mismatch

MAJOR: Overture polygon 26.7x17.1m irregular is the whole clapboard house + spring house complex merged. Only the ~5.6m square spring house sculpted, placed in NW portion (Photo p.1 looking east puts stone block north/west of wing); rest of polygon empty. Position approximate.

## Gaps

- MAJOR footprint mismatch (see below); exact position/orientation within merged complex polygon approximate.
- Eave 3.5/peak 6.45/ventilator 7.7m by photo proportion; ML height 4.16m is whole-complex and not used as total.
- East door/stair/shelter arrangement from text; photo p.3 only glimpses it at frame edge - placement labeled inference. North window inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
