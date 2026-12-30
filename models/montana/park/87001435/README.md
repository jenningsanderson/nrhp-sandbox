---
nrhp_ref: '87001435'
nrhp_refs_all:
- '87001435'
name: Northeast Entrance Station
state: montana
county: Park
county_slug: park
city: Yellowstone National Park
address: US 212
gers_id: 362e05b5-b5eb-4e28-998d-782ce305c792
status: finished
publishable: true
held_reason: null
lon: -110.01038642857144
lat: 45.004509142857145
eave_height_m: 4.12
total_height_m: 6.16
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001435.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001435.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001435
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Polygon covers checking station only as solid stepped hexagon including drive-through
    voids, east projection only at south; voids carved in model. Ranger residence (second nominated building)
    has no footprint here, not modeled.
  gaps_count: null
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001435.py
model_file: models/montana/park/models-by-gers/362e05b5-b5eb-4e28-998d-782ce305c792.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.01038642857144
  lat: 45.004509142857145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000bbd6dea7aa805bc060e97c7896804640e9263108ac805bc0d74d29af9580464079e75086aa805bc0fef334609080464045dac69fa8805bc0d9e9077591804640a99f3715a9805bc0bb9c121093804640971aa19fa9805bc0684293c492804640bbd6dea7aa805bc060e97c7896804640
  bbox:
  - -110.0105
  - 45.004406
  - -110.010292
  - 45.004592
  index_anchor_offset_m: 3.93
---

# 87001435 — Northeast Entrance Station

US 212, Yellowstone National Park, Park County, Montana.

Status **finished**. GERS `362e05b5-b5eb-4e28-998d-782ce305c792`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001435.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- checking station spans most of road--Montana Highway 212
- central office is flanked by two small wings on the north and south that are connected to the central portion by a gable roof
- two lanes of the entrance road pass through those roof-covered spaces between the central portion and its wings
- foundation is concrete with a rubble masonry veneer
- lodgepole pine logs ... saddle-coped joints at corners ... oakum rope chinking
- gentle concave curve of the log ends from the foundation up to the eaves

## Footprint mismatch

Polygon covers checking station only as solid stepped hexagon including drive-through voids, east projection only at south; voids carved in model. Ranger residence (second nominated building) has no footprint here, not modeled.

## Gaps

- S
- e
- e
-  
- R
- E
- V
- I
- E
- W
- .
- m
- d
-  
- g
- a
- p
- s
-  
- s
- e
- c
- t
- i
- o
- n

## Judge / review summary

_No judge/review summary recorded in index.yaml._
