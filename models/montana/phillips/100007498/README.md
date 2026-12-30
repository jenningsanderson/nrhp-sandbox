---
nrhp_ref: '100007498'
nrhp_refs_all:
- '100007498'
name: Edwards & McLellan Block
state: montana
county: Phillips
county_slug: phillips
city: Malta
address: 101 South 1st St. East
gers_id: 771b3d57-9745-4aeb-9939-12f4f086179c
status: finished
publishable: true
held_reason: null
lon: -107.87193428571429
lat: 48.359227714285716
eave_height_m: 5.43
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007498
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is a 27x98m merged block extending south; model anchored
    at NW corner, 19m E-W x 22.5m N-S with south wall at polygon step (y=28.1). Rest of polygon is adjoining/merged
    buildings, left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100007498.py
model_file: models/montana/phillips/models-by-gers/771b3d57-9745-4aeb-9939-12f4f086179c.gltf
index: models/montana/phillips/index.yaml
anchor:
  lon: -107.87193428571429
  lat: 48.359227714285716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000070000009cfa40f2cef75ac0ada580b4ff2d48404e4354e1cff75ac0ada580b4ff2d4840077de9edcff75ac089618731e92d48402e3d9aeac9f75ac0b8e52329e92d4840a587a1d5c9f75ac0e5d3635b062e48409cfa40f2cef75ac0b54fc763062e48409cfa40f2cef75ac0ada580b4ff2d4840
  bbox:
  - -107.872066
  - 48.358678
  - -107.871694
  - 48.35957
  index_anchor_offset_m: 23.03
---

# 100007498 — Edwards & McLellan Block

101 South 1st St. East, Malta, Phillips County, Montana.

Status **finished**. GERS `771b3d57-9745-4aeb-9939-12f4f086179c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007498.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The brick building features forty-three feet of plate glass display windows, and Chicago style windows on the upper level
- Decorative elements include flat arches, second-story pilasters, recessed panels, and a metal cornice
- Edwards & McLellan Block, north and west elevations, view to the southeast
- retail space, ten second-story offices, and basement plumbing and tin shops

## Footprint mismatch

MAJOR: Overture footprint is a 27x98m merged block extending south; model anchored at NW corner, 19m E-W x 22.5m N-S with south wall at polygon step (y=28.1). Rest of polygon is adjoining/merged buildings, left empty.

## Gaps

- NPS PDFs Unknown Asset; evidence is Historic Montana sign text + nomination photos (1910; Sep 2021 north/west elevations, cornice detail), not full S7
- Building width 19m estimated from photo proportions and 43ft plate-glass figure; no dimensioned plan
- East/south elevations unseen, sparse windows inferred; heights from photo, ML 5.43m rejected
- Pressed-metal cornice ornament simplified to green band

## Judge / review summary

_No judge/review summary recorded in index.yaml._
