---
nrhp_ref: '83001071'
nrhp_refs_all:
- '83001071'
name: Belmont Hotel
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 430 N. Higgins Ave.
gers_id: c6ce9672-b73f-4a20-bef4-2e6747706a05
status: finished
publishable: true
held_reason: null
lon: -113.9925218
lat: 46.8735773
eave_height_m: 6.31
total_height_m: 11.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001071
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon front edge 17.7m matches photo front, but depth is 41m
    ENE (merged block/rear buildings); north photo p.1 shows a short side elevation with 1 window/floor.
    Model is Belmont only, 17.7x16m from the front edge; remainder of polygon left empty. Victoria Hotel
    (south, not nominated) not modeled.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001071.py
model_file: models/montana/missoula/models-by-gers/c6ce9672-b73f-4a20-bef4-2e6747706a05.gltf
index: models/montana/missoula/index.yaml
---

# 83001071 — Belmont Hotel

430 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `c6ce9672-b73f-4a20-bef4-2e6747706a05`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001071.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story masonry and wood frame structure with a flat roof
- west or front facade is a two bay arrangement with a thickened division which functions as a narrow stair entry on the ground floor
- bays of the upper two floors consist of two windows with masonry vertical divisions and inset masonry spandrel panels
- blind arcade corbelled brick cornice
- hard salmon-colored face brick
- Side and rear elevations have segmental brick arched windows

## Footprint mismatch

MAJOR: Overture polygon front edge 17.7m matches photo front, but depth is 41m ENE (merged block/rear buildings); north photo p.1 shows a short side elevation with 1 window/floor. Model is Belmont only, 17.7x16m from the front edge; remainder of polygon left empty. Victoria Hotel (south, not nominated) not modeled.

## Gaps

- Depth 16m estimated from north-elevation photo proportion; no dimension in nomination - rear wall position is inference
- Overture ML height 6.31m rejected as incompatible with 3 tall stories; parapet 10.6m/piers 11.1m by photo proportion
- Rear/south window grids inferred from text (segmental arches); no rear photo
- Ground storefronts altered (text); modeled as 1982 photo state incl. half-timber north bay

## Judge / review summary

_No judge/review summary recorded in index.yaml._
