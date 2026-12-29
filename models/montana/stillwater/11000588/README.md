---
nrhp_ref: '11000588'
nrhp_refs_all:
- '11000588'
name: Atlas Block
state: montana
county: Stillwater
county_slug: stillwater
city: Columbus
address: 523 & 528 E. Pike Ave.
gers_id: 0f4993de-73cd-42a5-b4b0-e08c95706075
status: finished
publishable: true
held_reason: null
lon: -109.2526551
lat: 45.6372035
eave_height_m: 6.09
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000588
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture ML footprint merged row - south edge 39.7m vs nominated frontage
    45ft/13.7m (includes Columbus Mercantile east and 1-storey neighbour west); depth ~40.6m matches Atlas
    Bar. Evidence form centred on south Pike Ave edge; exact position within merged polygon is inferred,
    not surveyed.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/11000588.py
model_file: models/montana/stillwater/models-by-gers/0f4993de-73cd-42a5-b4b0-e08c95706075.gltf
index: models/montana/stillwater/index.yaml
---

# 11000588 — Atlas Block

523 & 528 E. Pike Ave., Columbus, Stillwater County, Montana.

Status **finished**. GERS `0f4993de-73cd-42a5-b4b0-e08c95706075`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000588.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- faces south onto Pike Avenue
- The Atlas Bar measures 25 feet in width by 140 feet long
- former Annin and Banks Dry Goods measures 20 feet wide by 104 feet long
- membrane roof covers the flat roof
- Two brick chimneys protrude from the roof near the rear
- rusticated sandstone ashlar pilasters at each end and one at the center

## Footprint mismatch

MAJOR: Overture ML footprint merged row - south edge 39.7m vs nominated frontage 45ft/13.7m (includes Columbus Mercantile east and 1-storey neighbour west); depth ~40.6m matches Atlas Bar. Evidence form centred on south Pike Ave edge; exact position within merged polygon is inferred, not surveyed.

## Gaps

- Photos PDF not digitized (placeholder); used Text-PDF embedded photos pp.28,33,35,37,39,41
- Parapet 7.4m by photo proportion; Overture ML height 6.09m rejected as too low for 2 tall storeys + frieze
- Recessed/canted storefronts approximated as dark recess panels with display windows; sign lettering not modeled
- Position within merged footprint inferred (centred on south edge)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
