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
lon: -113.9939201
lat: 46.8715404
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
