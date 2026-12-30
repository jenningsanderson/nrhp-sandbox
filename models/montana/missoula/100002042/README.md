---
nrhp_ref: '100002042'
nrhp_refs_all:
- '100002042'
name: Mineral Peak Lookout
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: Mineral Peak, Lolo National Forest
gers_id: 6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69
status: finished
publishable: true
held_reason: null
lon: -113.81317208
lat: 47.003517599999995
eave_height_m: 3.0
total_height_m: 20.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002042
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM footprint 5.2m square approx catwalk extent (evidence catwalk 6.1m);
    house/tower evidence dims centred on footprint. Guy wires extend beyond footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100002042.py
model_file: models/montana/missoula/models-by-gers/6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.81317208
  lat: 47.003517599999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000b9b8d7930a745cc03c2c79e173804740dc8b1eae0b745cc0952fc3da738047402a6e81a90b745cc0fb70355772804740079b3a8f0a745cc0a26deb5d72804740b9b8d7930a745cc03c2c79e173804740
  bbox:
  - -113.8132129
  - 47.0034894
  - -113.8131445
  - 47.0035364
  index_anchor_offset_m: 0.72
---

# 100002042 — Mineral Peak Lookout

Mineral Peak, Lolo National Forest, Missoula, Missoula County, Montana.

Status **finished**. GERS `6c9716f0-b2d5-4e4a-a0b6-65cbf7cc3b69`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002042.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 14 ft. by 14 ft. wood frame building with a pyramidal roof built atop a 53 foot-high, timber tower
- pyramidal roof is covered with sawn cedar shingles, stained green
- ribbon of four, nine-light windows west of the door
- remaining three walls each contain a ribbon of five, four-light wood window sashes
- 3-ft. wide catwalk extends along all four walls
- four-section, straight-leg tower is braced with four guy wires

## Footprint mismatch

Minor: OSM footprint 5.2m square approx catwalk extent (evidence catwalk 6.1m); house/tower evidence dims centred on footprint. Guy wires extend beyond footprint.

## Gaps

- Photos PDF fetch returned placeholder image; photos viewed embedded in Text PDF pp.17-20
- Shutters modeled propped open as in photos though text says most remain closed
- Guy anchor distance approximate; noncontributing radio repeater excluded
- Stair flight routing inferred switchback to west catwalk opening

## Judge / review summary

_No judge/review summary recorded in index.yaml._
