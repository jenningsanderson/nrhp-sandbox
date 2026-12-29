---
nrhp_ref: '88001285'
nrhp_refs_all:
- '88001285'
name: Wamsley, Other C., House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 200 N. Fifth St.
gers_id: 7f7138f9-0b66-4de1-98eb-4b999138a400
status: finished
publishable: true
held_reason: null
lon: -114.1614976
lat: 46.2480628
eave_height_m: 3.81
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001285
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM octagon 13.2x13.3m incl. porch used as porch outer line; body inset
    ~1.9m for porch depth. South-east footprint notch ignored. Footprint otherwise fits octagonal evidence.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001285.py
model_file: models/montana/ravalli/models-by-gers/7f7138f9-0b66-4de1-98eb-4b999138a400.gltf
index: models/montana/ravalli/index.yaml
---

# 88001285 — Wamsley, Other C., House

200 N. Fifth St., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `7f7138f9-0b66-4de1-98eb-4b999138a400`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001285.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- large, two story, wood frame building
- The building is octagonal in plan
- wraparound front porch which is a hip roof affair supported by concrete cut stone blocks
- Doric columns rest on top of the stone pillars
- small shed dormer projecting in vertical axis above the door
- triangular, two-window bay that projects at a 90-degree angle from the second story wall surface directly above the main entry

## Footprint mismatch

Minor: OSM octagon 13.2x13.3m incl. porch used as porch outer line; body inset ~1.9m for porch depth. South-east footprint notch ignored. Footprint otherwise fits octagonal evidence.

## Gaps

- Overture ML height 3.81m rejected as porch-roof reading; eave 6.4m/ridge 8.35m/dormer cap 8.8m by text+photo proportion
- Siding colour inferred light grey-green from B/W photo; asbestos wavy-bottom siding rendered as clapboard texture
- Rear (west/NW/SW) fenestration inferred paired windows per text; only east/NE photo exists
- Garage/woodshed at back not modeled (secondary)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
