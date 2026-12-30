---
nrhp_ref: '100009561'
nrhp_refs_all:
- '100009561'
name: Ruffatto School
state: montana
county: Richland
county_slug: richland
city: Brockton
address: 31600 Road 154
gers_id: 74fc85d4-e358-458e-8d98-0d9644327180
status: finished
publishable: true
held_reason: null
lon: -104.88604178
lat: 48.12804056
eave_height_m: 21.1
total_height_m: 6.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009561
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor mismatch: ML rectangle 15.3x6.6m followed for overall extent, but polygon
    does not show the narrower 1919 vestibule inset at the west end (photo); vestibule modeled 4.3m wide
    vs main block 6.6m.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100009561.py
model_file: models/montana/richland/models-by-gers/74fc85d4-e358-458e-8d98-0d9644327180.gltf
index: models/montana/richland/index.yaml
anchor:
  lon: -104.88604178
  lat: 48.12804056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000039c25895b3385ac0a9a3e36a64104840a85725ecb6385ac08b2e145564104840025b6fe5b6385ac0fd1d40756210484092c5a28eb3385ac086d3388a6210484039c25895b3385ac0a9a3e36a64104840
  bbox:
  - -104.8861647
  - 48.1280047
  - -104.8859593
  - 48.1280645
  index_anchor_offset_m: 1.64
---

# 100009561 — Ruffatto School

31600 Road 154, Brockton, Richland County, Montana.

Status **finished**. GERS `74fc85d4-e358-458e-8d98-0d9644327180`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009561.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- School District 71 trustees authorized construction of two schools (1914) (Historic Montana item 3555)
- the Ruffattos lifted the schoolhouse onto logs, and horse teams hauled the building to this location (1918)
- installation of a new wood stove and construction of a vestibule addition for storing winter clothes (1919)
- NR facade photo (Terry Halden 2023): weathered clapboard, steep silver metal gable roofs, 5-window band, boarded vestibule window, brick chimney

## Footprint mismatch

Minor mismatch: ML rectangle 15.3x6.6m followed for overall extent, but polygon does not show the narrower 1919 vestibule inset at the west end (photo); vestibule modeled 4.3m wide vs main block 6.6m.

## Gaps

- NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked 2026-12-17 sequentially with 2s pauses); no nomination text/photos read. Montana SHPO ArcGIS nomination-PDF download approval timed out 2026-12-17 and was not retried - needs user approval to fetch the final nomination for verification.
- Evidence is Historic Montana item 3555 sign text + 1 NR facade photo; north/east elevations inferred
- Principal long side taken as south (Road 154 frontage); photo compass orientation unverified
- Heights by photo proportion: main eave 3.1/ridge 6.4m, vestibule ridge 5.1m; Overture ML height 21.1m rejected as absurd for a one-room school
- Boarded vestibule gable window modeled as wall-colour panel; paint remnants/weathering not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
