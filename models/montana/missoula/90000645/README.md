---
nrhp_ref: '90000645'
nrhp_refs_all:
- '90000645'
name: Brunswick Hotel
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 223 Railroad St.
gers_id: 32e4711f-c941-4473-8f40-a4317236a8e4
status: finished
publishable: true
held_reason: null
lon: -113.99441772
lat: 46.87634142
eave_height_m: 7.69
total_height_m: 7.69
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000645
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000645.py
model_file: models/montana/missoula/models-by-gers/32e4711f-c941-4473-8f40-a4317236a8e4.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99441772
  lat: 46.87634142
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000005a187d60a27f5cc03dcc03fd2a70474010296101a77f5cc00503be912f70474080b0f8f2a77f5cc0e9f582aa2c704740dc69c6fda27f5cc0eb01f390297047405a187d60a27f5cc03dcc03fd2a704740
  bbox:
  - -113.9946258
  - 46.8762685
  - -113.9942857
  - 46.8764517
  index_anchor_offset_m: 1.8
---

# 90000645 — Brunswick Hotel

223 Railroad St., Missoula, Missoula County, Montana.

Status **finished**. GERS `32e4711f-c941-4473-8f40-a4317236a8e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000645.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, triangular-shaped building
- painted stretcher bond, low-fire brick
- clipped corner, a flat roof with a dentilated cornice
- seven northside bays, two westside bays, six southside bays, all separated by brick pilasters
- upstairs windows are narrow with two-tiered header relief arches with sandstone sills
- windows on the south side of the building have been infilled with brick

## Gaps

- FOOTPRINT MISMATCH (major, provisional low match): footprint clipped corner is EAST/SE, text+photo p.1 put clipped corner+balcony at SW between west and south facades. Balcony/arched door/storefront placed on footprint clipped edge for recognition plus small SW balcony per text; coordinator re-match/verify.
- Sign lettering modeled as dark panel only, no text geometry.
- Pilasters same brick material, read mainly by capitals/shadow; NW recessed entry simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
