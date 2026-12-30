---
nrhp_ref: '87001558'
nrhp_refs_all:
- '87001558'
name: Bell Station Store
state: oregon
county: Clackamas
county_slug: clackamas
city: Portland
address: 9300 S.E. Bell Ave.
gers_id: 2da41b96-c8cb-42cb-a09d-494ebb3709ab
status: finished
publishable: true
held_reason: null
lon: -122.59260284
lat: 45.455776459999996
eave_height_m: 6.2
total_height_m: 8.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001558
  review: pipeline/manual-review/87001558-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 17.3x10.1m axis-aligned; main north 7m + south addition 3.1m fills it
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001558.py
model_file: models/oregon/clackamas/models-by-gers/2da41b96-c8cb-42cb-a09d-494ebb3709ab.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.59260284
  lat: 45.455776459999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000041bd7bfeba55ec0bcfd5eaf55ba4640041bd7bfeba55ec020ff16ae58ba4640262a6563efa55ec020ff16ae58ba4640262a6563efa55ec0bcfd5eaf55ba4640041bd7bfeba55ec0bcfd5eaf55ba4640
  bbox:
  - -122.5927361
  - 45.4557399
  - -122.592514
  - 45.4558313
  index_anchor_offset_m: 2.0
---

# 87001558 — Bell Station Store

9300 S.E. Bell Ave., Portland, Clackamas County, Oregon.

Status **finished**. GERS `2da41b96-c8cb-42cb-a09d-494ebb3709ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001558.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 17.3x10.1m axis-aligned; main north 7m + south addition 3.1m fills it

## Gaps

- Render1 fix: AZ to west false-front/south addition, addition roof slab; neon sign and sign panel not modeled; rear additions simplified into south addition mass
- Main/addition split estimated from photos within footprint

## Judge / review summary

independentReview: recorded (separate agent)
