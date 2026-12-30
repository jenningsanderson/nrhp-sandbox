---
nrhp_ref: '90000644'
nrhp_refs_all:
- '90000644'
name: Apartment Building at 116 Spruce Street
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 116 W. Spruce St.
gers_id: e38122cc-4d91-4e08-a52d-74b49cd529b9
status: finished
publishable: true
held_reason: null
lon: -113.9936525
lat: 46.87461775
eave_height_m: 6.62
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000644.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000644.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000644
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM footprint is an 18.4x6.5m parallelogram; nomination T-plan
    + photo door-scale give ~10.4m front bar (bay+porch) and ~6.8m rear stem. Model is evidence T oriented
    to footprint long axis (front SSW to Spruce, depth NNE, total depth incl. porches ~18m); front bar
    extends beyond footprint sides. ML height 6.62m rejected as low for two tall stories; eave 7.4/cornice
    7.7 by photo pr…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000644.py
model_file: models/montana/missoula/models-by-gers/e38122cc-4d91-4e08-a52d-74b49cd529b9.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9936525
  lat: 46.87461775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000060000009555c7e0977f5cc053510658f56f47401101e209987f5cc0dc06ff6cf56f47404051346a997f5cc00e130d52f06f47405ffa4d17987f5cc07468eca6ef6f474030aafbb6967f5cc0d61bb5c2f46f47409555c7e0977f5cc053510658f56f4740
  bbox:
  - -113.9937387
  - 46.8745011
  - -113.9935739
  - 46.8746773
  index_anchor_offset_m: 3.17
---

# 90000644 — Apartment Building at 116 Spruce Street

116 W. Spruce St., Missoula, Missoula County, Montana.

Status **finished**. GERS `e38122cc-4d91-4e08-a52d-74b49cd529b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000644.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- T-shaped, two-story, polychrome brick veneered, Queen Anne style apartment building with flat roof and side stepped roof
- westside polygonal bay, a two-story front porch, and a stone foundation
- The crown cornice is rusticated sandstone over a corbelled polychrome belt course
- windows in the bay are narrow, wood frame, doublehung, one-over-one with vertical stretcher flat arches and rusticated sandstone sills
- windows in the east-side front bay are wood frame, double-hung, thirty-over-one units
- two story porch has a gently sloping hip roof with plain fascia, turned porch support posts with scrolled brackets and spindled wood balustrade

## Footprint mismatch

MAJOR: Overture/OSM footprint is an 18.4x6.5m parallelogram; nomination T-plan + photo door-scale give ~10.4m front bar (bay+porch) and ~6.8m rear stem. Model is evidence T oriented to footprint long axis (front SSW to Spruce, depth NNE, total depth incl. porches ~18m); front bar extends beyond footprint sides. ML height 6.62m rejected as low for two tall stories; eave 7.4/cornice 7.7 by photo proportion.

## Gaps

- Front-bar width/depth split inferred from photo door scale + T-plan text; no dimensioned plan in nomination
- Side/rear window counts inferred from text rhythm; photos show front (p.1) and rear (p.3) only
- Polychrome brick pattern and 30/1 sash division approximated with material color + mullions; no photo textures
- Porch bracket scrollwork simplified to blocks

## Judge / review summary

_No judge/review summary recorded in index.yaml._
