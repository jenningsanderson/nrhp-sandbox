---
nrhp_ref: '80003321'
nrhp_refs_all:
- '80003321'
name: Central Point Public School
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 450 S. 4th St.
gers_id: e0a8891a-5382-43ca-a207-8c28b15d7396
status: held
publishable: false
held_reason: Footprint is whole merged school campus (6506m2) vs historic block 551m2; modelled historic
  block only, placement inferred, needs rematch
lon: -122.9124552
lat: 42.371718
eave_height_m: 10.6
total_height_m: 20.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003321
  review: pipeline/manual-review/80003321-REVIEW.md
quality:
  verdict: held
  held_reason: Footprint is whole merged school campus (6506m2) vs historic block 551m2; modelled historic
    block only, placement inferred, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 6506, ''textBlockAreaM2'': 551, ''note'': ''campus polygon
    includes 1925 high school, Camp White cottages and later buildings per nomination text''}'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003321.py
model_file: models/oregon/jackson/models-by-gers/e0a8891a-5382-43ca-a207-8c28b15d7396.gltf
index: models/oregon/jackson/index.yaml
---

# 80003321 — Central Point Public School

450 S. 4th St., Central Point, Jackson County, Oregon.

Status **held** — held: Footprint is whole merged school campus (6506m2) vs historic block 551m2; modelled historic block only, placement inferred, needs rematch. GERS `e0a8891a-5382-43ca-a207-8c28b15d7396`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003321.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintAreaM2': 6506, 'textBlockAreaM2': 551, 'note': 'campus polygon includes 1925 high school, Camp White cottages and later buildings per nomination text'}

## Gaps

- HELD: queue footprint 6506m2/112x130m is the whole merged campus (1925 high school + cottages + later buildings), not the 551m2 historic block; block modelled at text dims on street-grid orientation in northern complex, placement inferred - needs rematch
- Tower/chimney heights from photo proportions; fire escapes in photos omitted
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)
