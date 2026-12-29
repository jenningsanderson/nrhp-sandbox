---
nrhp_ref: '97001452'
nrhp_refs_all:
- '97001452'
name: Saco Mercantile
state: montana
county: Phillips
county_slug: phillips
city: Saco
address: 201 Taylor St.
gers_id: 91301958-9d1f-403b-b4bf-6b04e171213c
status: finished
publishable: true
held_reason: null
lon: -107.3434759
lat: 48.4566434
eave_height_m: 5.0
total_height_m: 9.62
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001452.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001452.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001452
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97001452.py
model_file: models/montana/phillips/models-by-gers/91301958-9d1f-403b-b4bf-6b04e171213c.gltf
index: models/montana/phillips/index.yaml
---

# 97001452 — Saco Mercantile

201 Taylor St., Saco, Phillips County, Montana.

Status **finished**. GERS `91301958-9d1f-403b-b4bf-6b04e171213c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97001452.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story brick building designed in the Western Commercial style
- central entrance flanked by display windows
- Engaged pilasters enframe the storefront
- third pilaster divides the upper story into two equal parts, each part houses two double-hung windows
- ornate metal and brick cornice crowns the front
- parapet walls step down toward the rear

## Gaps

- FOOTPRINT MISMATCH MAJOR: Overture/OSM merges western neighbour and notches NW quadrant; full 13.72x30.02m rectangle sculpted per text/photos, west-neighbour area left empty.
- Boarded upper front windows + corrugated mid-facade band + covered transom sculpted as photographed (alterations, reversible per text).
- Lee painted sign modeled as blank panel (no lettering texture). East lean-to neighbour not modeled. Parapet 8.7m photo ratio, no Overture height.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
