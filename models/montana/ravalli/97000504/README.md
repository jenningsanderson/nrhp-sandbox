---
nrhp_ref: '97000504'
nrhp_refs_all:
- '97000504'
name: Etna School
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 2853 Eastside Hwy.
gers_id: 083dddf4-14df-4406-ab59-80d4c134e1a2
status: finished
publishable: true
held_reason: null
lon: -114.09479244444444
lat: 46.4329636
eave_height_m: 5.7
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000504
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000504.py
model_file: models/montana/ravalli/models-by-gers/083dddf4-14df-4406-ab59-80d4c134e1a2.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09479244444444
  lat: 46.4329636
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000ceb4b39e10865cc02159c0046e3747408ba2ac8413865cc06e241aee6d374740afee586c13865cc01e9ac3ff67374740f200608610865cc0d1ce691668374740ce9daa8c10865cc07dcad69f693747406faf16e90f865cc0fa47dfa469374740c8c969f40f865cc02864e76d6c37474027b8fd9710865cc0abe6de686c374740ceb4b39e10865cc02159c0046e374740
  bbox:
  - -114.0949413
  - 46.4328613
  - -114.0947211
  - 46.433045
  index_anchor_offset_m: 3.12
---

# 97000504 — Etna School

2853 Eastside Hwy., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `083dddf4-14df-4406-ab59-80d4c134e1a2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000504.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-story, two-room brick schoolhouse constructed in Prairie Style
- symmetrical, rectangular design, with gently-pitched hip roof capped by a small square tower
- Two small brick chimneys project above the roof planes
- On the east, the primary facade is dominated by a large projecting entry porch featuring a single, round arch opening
- opening is framed by engaged pilasters which visually and structurally support the round brick arch
- A single wooden door is set in the recess

## Gaps

- FOOTPRINT FLAG: west deck and NW sitting-room addition project west beyond the ML footprint (straight west edge) per text+photos pp.1,11,15; east porch projection is in footprint.
- ML height 5.70 treated as approx ridge; eave/cupola heights inferred from photo proportions, not surveyed.
- Brick color red-brown inferred (B/W photos; text brick only); scalloped shingle trim and multipane muntins simplified.
- Skylights/small attic gable window from text (interior conversion, 'not detectable from outside') omitted except porch pediment vent seen p.7.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
