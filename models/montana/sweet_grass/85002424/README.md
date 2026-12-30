---
nrhp_ref: '85002424'
nrhp_refs_all:
- '85002424'
name: Grand Hotel
state: montana
county: Sweet Grass
county_slug: sweet_grass
city: Big Timber
address: 139 McLeod
gers_id: e44a81ae-e570-4475-aa8e-80bc5a445286
status: finished
publishable: true
held_reason: null
lon: -109.95431874
lat: 45.83444872
eave_height_m: 6.59
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002424.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002424.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002424
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture/OSM rectangle 26.19x17.0m has no clipped corner; 2.4m chamfer cut
    at S corner per text/photo p.1. Parapet 7.6m by photo proportion vs Overture ML height 6.59m (rejected
    as low for tall storefront floor + upper floor + parapet).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/85002424.py
model_file: models/montana/sweet_grass/models-by-gers/e44a81ae-e570-4475-aa8e-80bc5a445286.gltf
index: models/montana/sweet_grass/index.yaml
anchor:
  lon: -109.95431874
  lat: 45.83444872
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000cd7dcdcd127d5bc09ad42bc0d2ea464036221807177d5bc014d5b6bccdea4640e42c91b0147d5bc0997dc3e9c9ea46407b884677107d5bc01f7d38edceea4640cd7dcdcd127d5bc09ad42bc0d2ea4640
  bbox:
  - -109.9545305
  - 45.8342869
  - -109.95413
  - 45.8345566
  index_anchor_offset_m: 3.11
---

# 85002424 — Grand Hotel

139 McLeod, Big Timber, Sweet Grass County, Montana.

Status **finished**. GERS `e44a81ae-e570-4475-aa8e-80bc5a445286`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85002424.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The two story, masonry Grand Hotel is prominently located at the corner of 2nd Avenue and McLeod Street
- Uncoursed sandstone foundation walls extend to the second floor level
- Brick is used for the primary facade, the entire second story, and the rear additions
- main entrance to the hotel dining room and office was set in the clipped corner at a 45 degree angle
- Recessed brick panels are found between the first and second floors, and above each second story window
- Parapet corbeling provides a visually appealing pattern at the cornice

## Footprint mismatch

Minor: Overture/OSM rectangle 26.19x17.0m has no clipped corner; 2.4m chamfer cut at S corner per text/photo p.1. Parapet 7.6m by photo proportion vs Overture ML height 6.59m (rejected as low for tall storefront floor + upper floor + parapet).

## Gaps

- Painted signs/HOTEL lettering represented as blank sign panels (no photo textures, no text geometry)
- Rear fire escape simplified
- Unseen interior/rear-addition detail inferred from pp.3,5,7
- Height is photo-proportion estimate, not surveyed

## Judge / review summary

_No judge/review summary recorded in index.yaml._
