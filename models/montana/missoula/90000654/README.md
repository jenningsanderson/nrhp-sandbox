---
nrhp_ref: '90000654'
nrhp_refs_all:
- '79003720'
- '90000654'
name: Dixon--Duncan Block
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 232--240 N. Higgins Ave.
gers_id: 83c9d970-6bea-4d05-993f-9fba135d09c7
status: finished
publishable: true
held_reason: null
lon: -113.99381504444445
lat: 46.871504188888885
eave_height_m: 6.5
total_height_m: 9.32
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000654.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000654.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000654
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'YES merged: footprint west edge 30.0m/depth 35.6m spans neighbours; sculpted 17.0m
    x 22m evidence form (7 arches 1+3+3 in photos pp.1,3, contra photo-synthesis count 6) centred on Higgins
    edge, rotated to diagonal grid.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000654.py
model_file: models/montana/missoula/models-by-gers/83c9d970-6bea-4d05-993f-9fba135d09c7.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99381504444445
  lat: 46.871504188888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000a66494c2977f5cc03982af43906f4740f04284c99e7f5cc0d2aa9674946f474019e76f42a17f5cc09a82eb408c6f474076ee2c309a7f5cc0310cb32b886f4740c3d32b65997f5cc0897956d28a6f4740fea325459a7f5cc06bbccf4c8b6f474052ea37b8997f5cc0e761b2028d6f47404199ebd9987f5cc0ca62ac808c6f4740a66494c2977f5cc03982af43906f4740
  bbox:
  - -113.9942175
  - 46.8713431
  - -113.9936377
  - 46.871718
  index_anchor_offset_m: 8.94
---

# 90000654 — Dixon--Duncan Block

232--240 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `83c9d970-6bea-4d05-993f-9fba135d09c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000654.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, vernacular Romanesque-style commercial building with a brick facade, round arched, upper level windows and three street level entryways
- brick parapet with three capped battlements over a projecting molded metal cornice
- three unequal bays separated by brick and granite pilasters
- A bay to the north side of the facade has only one arched upstairs window
- narrow, tapered dentilation joined at the bottom by a brick belt course
- stone belt course with brick dentilation separates the street level from the second floor

## Footprint mismatch

YES merged: footprint west edge 30.0m/depth 35.6m spans neighbours; sculpted 17.0m x 22m evidence form (7 arches 1+3+3 in photos pp.1,3, contra photo-synthesis count 6) centred on Higgins edge, rotated to diagonal grid.

## Gaps

- GERS footprint is a merged block polygon (30.0m Higgins frontage, ~35.6m depth); evidence facade ~17m wide sculpted centred on the footprint west edge -- segment position along merged frontage and 22m depth are inference
- Brick colour tone inference from B&W photos; sign lettering not modelled (no photo textures)
- Party-wall elevations plain; rear addition (1912-21) not separately articulated

## Judge / review summary

_No judge/review summary recorded in index.yaml._
