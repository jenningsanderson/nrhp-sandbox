---
nrhp_ref: '90000651'
nrhp_refs_all:
- '90000651'
name: Missoula Laundry Company
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 111 E. Spruce St.
gers_id: 056c9146-550e-42ba-804f-229c57b1443d
status: finished
publishable: true
held_reason: null
lon: -113.9919538
lat: 46.8734880125
eave_height_m: 6.11
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000651
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000651.py
model_file: models/montana/missoula/models-by-gers/056c9146-550e-42ba-804f-229c57b1443d.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9919538
  lat: 46.8734880125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000080000003c0444777f7f5cc09e57e13bd66f474004e275fd827f5cc03f462f59cb6f47404af2b7987a7f5cc0838f1c44c66f47405c3233d8797f5cc0b726dd96c86f4740f783cb74797f5cc0db44775ac86f4740ff0758ab767f5cc00c207c28d16f474014ae47e17a7f5cc02f7a5d75d36f47403c0444777f7f5cc09e57e13bd66f4740
  bbox:
  - -113.99237
  - 46.8732381
  - -113.991618
  - 46.8737254
  index_anchor_offset_m: 3.09
---

# 90000651 — Missoula Laundry Company

111 E. Spruce St., Missoula, Missoula County, Montana.

Status **finished**. GERS `056c9146-550e-42ba-804f-229c57b1443d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000651.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, three-sectioned, vernacular and Art Deco commercial building with a crenelated roof, twelve front bays
- header crown cornice, and raised stretcher belt courses
- 2-foot-thick checkerboard panels
- header flat arches with centered keystones
- Blue letters on white painted background reading Missoula Textile Services
- west side of the west section of the building has a stepped roof

## Gaps

- Sign bands/panels are plain light bands; painted lettering not fabricated as geometry/texture.
- West/central/east front split 5/3/4 bays: central 3 and east 4 from text, west 5 inferred from twelve front bays total.
- Central crenellation height 7.0 m estimated from photo p.1; east parapet keeps Overture ML 6.11 m, west 5.8 m estimated.
- Rear cinder-block addition and roof vents/stack placement approximate; rear partly seen in p.5 only.
- Checkerboard/terra-cotta ornament is simplified geometry at recognition scale.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
