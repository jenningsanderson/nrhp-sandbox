---
nrhp_ref: '15000216'
nrhp_refs_all:
- '15000216'
name: Hayward Lodge
state: montana
county: Ravalli
county_slug: ravalli
city: Darby
address: On L. Como
gers_id: 88ad4d15-5888-4828-8c7b-b57d358d5189
status: finished
publishable: true
held_reason: null
lon: -114.24458381111111
lat: 46.06541765555556
eave_height_m: 5.0
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000216
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: OSM footprint (35.2x19.6m, named "Wood's Cabin") is a simplified chevron including
    deck, with no hexagon notch and asymmetric wing angles. Evidence form (16ft-side hexagon + 40ft wings)
    rooted inside it at footprint wing angles; polygon edges do not match wall lines.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/15000216.py
model_file: models/montana/ravalli/models-by-gers/88ad4d15-5888-4828-8c7b-b57d358d5189.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.24458381111111
  lat: 46.06541765555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000a999ffa1aa8f5cc02e4cf097600847401a805715ab8f5cc0ff8b0c175e0847401cc3adcca58f5cc0003620425c08474094b1906fa58f5cc0f9b42f455e084740beda519ca38f5cc004858b2661084740a079ef5ea48f5cc0210ec81462084740403d6cd8a58f5cc058b730c15f084740c27174f0a78f5cc07c03dda85f084740a999ffa1aa8f5cc02e4cf09760084740
  bbox:
  - -114.2448171
  - 46.0653155
  - -114.244361
  - 46.0654932
  index_anchor_offset_m: 3.94
---

# 15000216 — Hayward Lodge

On L. Como, Darby, Ravalli County, Montana.

Status **finished**. GERS `88ad4d15-5888-4828-8c7b-b57d358d5189`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000216.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- irregular plan consisting of a central hexagonal component and two rectangular gable-roofed additions
- Each side of the central hexagon measures 16 feet
- The 40 ft.-long wings cover two of the north-facing sections of the hexagon
- exterior walls of the lodge are covered with narrow, milled, faux-log wood siding
- roof exhibits open eaves with plain fascia boards and is covered with red, "fish scale" asphalt shingles
- A wooden deck extends along the entire south elevation and around the east end of the east wing

## Footprint mismatch

OSM footprint (35.2x19.6m, named "Wood's Cabin") is a simplified chevron including deck, with no hexagon notch and asymmetric wing angles. Evidence form (16ft-side hexagon + 40ft wings) rooted inside it at footprint wing angles; polygon edges do not match wall lines.

## Gaps

- Photos PDF is NPS not-digitized placeholder; site plan/photos viewed embedded in Text PDF pp.32-33,36-43.
- Only main lodge modeled; contributing ice house, outhouse, wood shed, generator shed and noncontributing vault toilet are separate resources, not modeled.
- Flagpole extends above reported total height (peak 7.1m; flagpole to ~9.7m).
- Heights by photo proportion; Overture area-default 5.0/9.68m rejected.
- Deck stairs simplified/not individually modeled at all three locations.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
