---
nrhp_ref: '02000725'
nrhp_refs_all:
- '02000725'
name: Carnegie Public Library
state: montana
county: Sweet Grass
county_slug: sweet_grass
city: Big Timber
address: 314 McLeod St.
gers_id: d3d10693-cbbb-4aa3-ab95-d5ac365931e3
status: finished
publishable: true
held_reason: null
lon: -109.95308894
lat: 45.83250916
eave_height_m: 6.48
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000725
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM footprint is a 27.0x19.1m rotated rectangle, ~1.6x linear the
    evidence building (~17.5m deep x 15.0m facade by door/triple-window proportion in Photos pp.1,3,5,9).
    Model is evidence-scaled, centered on the footprint centroid in footprint orientation (facade NE,
    text ''east''); polygon likely includes grounds or is an oversized/wrong join and is NOT filled.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/02000725.py
model_file: models/montana/sweet_grass/models-by-gers/d3d10693-cbbb-4aa3-ab95-d5ac365931e3.gltf
index: models/montana/sweet_grass/index.yaml
anchor:
  lon: -109.95308894
  lat: 45.83250916
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000976f229ffc7c5bc0ec5a311290ea464042db2049ff7c5bc0133e004e94ea464034356497037d5bc0f21da10b8fea4640be69faec007d5bc0367bfbce8aea4640976f229ffc7c5bc0ec5a311290ea4640
  bbox:
  - -109.9533442
  - 45.8323611
  - -109.9529188
  - 45.8326509
  index_anchor_offset_m: 3.32
---

# 02000725 — Carnegie Public Library

314 McLeod St., Big Timber, Sweet Grass County, Montana.

Status **finished**. GERS `d3d10693-cbbb-4aa3-ab95-d5ac365931e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000725.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular, brick building is constructed on a split river rock foundation, and features a daylight basement
- pedimented entry partially supported by Roman Tuscan columns; an elaborate boxed-eave with a moderate overhang and dentils beneath
- sandstone water table separates the river rock of the basement level from the rosecolored brick of the main story
- Wood shingles cover the hipped roof, and a brick interior chimney is located on the north side of the west slope
- three-bay facade (east elevation) is dominated by the centered, pedimented entry
- north and south bays each contain one set of tripled windows at both the first story and basement levels

## Footprint mismatch

MAJOR: Overture/OSM footprint is a 27.0x19.1m rotated rectangle, ~1.6x linear the evidence building (~17.5m deep x 15.0m facade by door/triple-window proportion in Photos pp.1,3,5,9). Model is evidence-scaled, centered on the footprint centroid in footprint orientation (facade NE, text 'east'); polygon likely includes grounds or is an oversized/wrong join and is NOT filled.

## Gaps

- MAJOR footprint mismatch (see footprintMismatch): model evidence-scaled inside oversized polygon.
- River-rock texture approximated with light stone material band (palette limit); no photo textures.
- Frieze lettering CARNEGIE LIBRARY not modeled (geometry band only).
- Heights by photo proportion (eave 6.15, ridge 9.4, chimney 9.9); manifest eave 6.48/total 9.68 from ML height superseded.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
