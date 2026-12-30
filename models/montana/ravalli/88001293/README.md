---
nrhp_ref: '88001293'
nrhp_refs_all:
- '88001293'
name: Wallin, Frank, House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 608 N. Seventh St.
gers_id: ff7e35af-218d-4492-92be-4d8f202ddf97
status: finished
publishable: true
held_reason: null
lon: -114.16502418888889
lat: 46.2523439
eave_height_m: 4.59
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001293
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM T-plan polygon (14.7x10.1 m) used for main massing and fits text/photo,
    but porch in SW notch is largely outside the polygon and angle bay projects ~0.55 m west of its straight
    west edge; broad rear addition is not separable in the polygon and is not separately massed.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001293.py
model_file: models/montana/ravalli/models-by-gers/ff7e35af-218d-4492-92be-4d8f202ddf97.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.16502418888889
  lat: 46.2523439
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000ff2a1b318e8a5cc085bb0e304e204740337dc04d908a5cc0a3d4b9fd4d20474057e07547908a5cc01a958a7c4d204740622cd32f918a5cc0fc1fbb664d20474045b7031a918a5cc003fdcfab4b2047406f224443908a5cc0f7f2f1bf4b204740fec5223c908a5cc0627bd22e4b20474094bcdf0d8e8a5cc06ee1d4624b204740ff2a1b318e8a5cc085bb0e304e204740
  bbox:
  - -114.1651115
  - 46.2522944
  - -114.1649203
  - 46.2523861
  index_anchor_offset_m: 0.98
---

# 88001293 — Wallin, Frank, House

608 N. Seventh St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `ff7e35af-218d-4492-92be-4d8f202ddf97`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001293.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one story, wood frame, gable front and cross gable building in a T-shape plan
- Projecting from the back is a broad addition with a moderate pitch gable
- rubble stone foundation, broad wood water table, drop-lap siding with vertical corner trim
- angle bay that has double hung windows on the sides and fixed picture with a colored glass transom
- hip roof, open porch with turned spindle columns and bracketing
- pairs of double hung 1/1 windows

## Footprint mismatch

Minor: OSM T-plan polygon (14.7x10.1 m) used for main massing and fits text/photo, but porch in SW notch is largely outside the polygon and angle bay projects ~0.55 m west of its straight west edge; broad rear addition is not separable in the polygon and is not separately massed.

## Gaps

- Broad rear addition not separable in footprint polygon; east block modeled as cross-gable main block, addition not separately massed.
- Porch sits in SW notch largely outside OSM polygon; angle bay projects ~0.55 m west of polygon edge.
- North/east fenestration inferred (single exterior photo, looking NE); slider placed on east back wall per text.
- Heights from photo proportion anchored to manifest total 6.56 m; colors from B&W photo (white siding, dark roof).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
