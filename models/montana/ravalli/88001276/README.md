---
nrhp_ref: '88001276'
nrhp_refs_all:
- '88001276'
name: McGlauflin House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 518 S. Eighth
gers_id: 03a7fc3f-ee9b-4ebb-9944-e327e904c3e9
status: finished
publishable: true
held_reason: null
lon: -114.1650867
lat: 46.2414391
eave_height_m: 4.61
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001276.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001276.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001276
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: OSM polygon merges main house + 1-story rear addition + later two-car garage (21m
    south edge, SE protrusion); model separates them by massing/roof height inside the outline. Garage
    modeled as attached lower block at SE protrusion, labeled later/non-historic in script.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001276.py
model_file: models/montana/ravalli/models-by-gers/03a7fc3f-ee9b-4ebb-9944-e327e904c3e9.gltf
index: models/montana/ravalli/index.yaml
---

# 88001276 — McGlauflin House

518 S. Eighth, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `03a7fc3f-ee9b-4ebb-9944-e327e904c3e9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001276.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- prominent two-story Craftsman Style, gable front home, resting on a rubble stone foundation
- one-third open porch that is below the second story portion of the building
- integral porch below the second story is supported by large, square wooden columns which are approximately 16 inches by 16 inches. There are three columns across the front
- second floor of this building is sided with 5 inch exposure wood shingles
- broad 6 to 8/12 pitched gable roof
- Rafter tails are exposed

## Footprint mismatch

OSM polygon merges main house + 1-story rear addition + later two-car garage (21m south edge, SE protrusion); model separates them by massing/roof height inside the outline. Garage modeled as attached lower block at SE protrusion, labeled later/non-historic in script.

## Gaps

- Only one photo (west front + south side); north dormer and rear addition/garage from text + footprint only
- Main-block depth (11.8m to footprint notch) may include part of rear addition; split is interpretation
- Wall color inferred from B/W photo; roof red per text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
