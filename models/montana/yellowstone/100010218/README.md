---
nrhp_ref: '100010218'
nrhp_refs_all:
- '100010218'
name: Crystal Ice & Fuel Company
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 19 North 22nd Street
gers_id: 23e39828-5d43-4596-b16c-78ed8c62486a
status: finished
publishable: true
held_reason: null
lon: -108.4978093
lat: 45.7855823
eave_height_m: 5.0
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010218.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010218.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010218
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Moderate: OSM footprint is a 43m-long diagonal strip; short NE edge (12.4m) taken
    as street front matching 3-bay photo, long body modeled as warehouse volume. If footprint merges adjacent
    structures, rear extent is overstated.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100010218.py
model_file: models/montana/yellowstone/models-by-gers/23e39828-5d43-4596-b16c-78ed8c62486a.gltf
index: models/montana/yellowstone/index.yaml
---

# 100010218 — Crystal Ice & Fuel Company

19 North 22nd Street, Billings, Yellowstone County, Montana.

Status **finished**. GERS `23e39828-5d43-4596-b16c-78ed8c62486a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100010218.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The century-old Crystal Ice & Fuel Company Building in downtown Billings, which historically supplied both fire (coal) and ice
- Crystal Ice & Fuel Company, 19 North 22nd Street, Billings, SG100010218, LISTED, 4/15/2024

## Footprint mismatch

Moderate: OSM footprint is a 43m-long diagonal strip; short NE edge (12.4m) taken as street front matching 3-bay photo, long body modeled as warehouse volume. If footprint merges adjacent structures, rear extent is overstated.

## Gaps

- NPS Text/Photos PDFs return Unknown Asset PNG (not digitized); no nomination S7 available - front photo only (Wikimedia Commons 2025, Jon Roanhaus CC BY-SA 4.0)
- Side/rear fenestration and rear loading door inferred unseen; roof form unseen, modeled flat behind parapet
- Heights estimated from photo proportion against door/window sizes
- Interior/warehouse volume divisions unknown

## Judge / review summary

_No judge/review summary recorded in index.yaml._
