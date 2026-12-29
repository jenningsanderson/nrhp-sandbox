---
nrhp_ref: '88001294'
nrhp_refs_all:
- '88001294'
name: Gordon House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 806 S. Fourth
gers_id: 634af22d-6d50-43f2-8fda-24d51692fb15
status: finished
publishable: true
held_reason: null
lon: -114.1587858
lat: 46.2387315
eave_height_m: 3.48
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001294
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Provisional/low-confidence join: OSM polygon 9.0x16.2m has its protrusion on the
    EAST side, opposite the described front square bay (west, per text + photo looking east); north garage
    absent from polygon. Model rooted in polygon extents with front west and bay west as described; east
    protrusion not modelled as bay. Overture height 3.48m is south-wing eave only; main eave 5.4m/ridge
    8.3m by storie…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001294.py
model_file: models/montana/ravalli/models-by-gers/634af22d-6d50-43f2-8fda-24d51692fb15.gltf
index: models/montana/ravalli/index.yaml
---

# 88001294 — Gordon House

806 S. Fourth, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `634af22d-6d50-43f2-8fda-24d51692fb15`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001294.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Building is a two-story, brick lower portion, wood-frame upper portion residence with a very steep pitched gable roof and two small projecting dormers facing 4th street
- A broad-width brick chimney is seen on the south end of the house, and to the north side of the house is a steep-pitched one car garage
- Siding on the second floor wood-frame portion is a 6 inch to 7 inch exposure wood clapboard siding
- big square bay that projects toward the front has a full-height shutter motif beside a relief panel multi-pane fixed window
- Front entry is a recessed integral part of the house
- Other windows include 4/4 double-hung windows in pairs, both in the dormers and on the first floor

## Footprint mismatch

Provisional/low-confidence join: OSM polygon 9.0x16.2m has its protrusion on the EAST side, opposite the described front square bay (west, per text + photo looking east); north garage absent from polygon. Model rooted in polygon extents with front west and bay west as described; east protrusion not modelled as bay. Overture height 3.48m is south-wing eave only; main eave 5.4m/ridge 8.3m by stories/photo (manifest total 7.07m low).

## Gaps

- North 1-car garage omitted (outside footprint, not in photo)
- Exact bay/entry geometry from single front photo; rear elevations inferred
- Diamond stair lite placed east per text, not photographed
- Brick/clapboard colours from B/W photo + materials text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
