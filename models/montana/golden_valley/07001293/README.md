---
nrhp_ref: 07001293
nrhp_refs_all:
- 07001293
name: Lavina State Bank
state: montana
county: Golden Valley
county_slug: golden_valley
city: lavina
address: 101 Main St.
gers_id: 0789a0cf-cac5-4038-82d1-bbba8975b407
status: finished
publishable: true
held_reason: null
lon: -108.93827958
lat: 46.29447836
eave_height_m: 4.26
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001293
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Good fit: ML footprint rectangle 16.3x7.9m, east short front / north long side
    matches text+photos. Height mismatch only (see gaps).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07001293.py
model_file: models/montana/golden_valley/models-by-gers/0789a0cf-cac5-4038-82d1-bbba8975b407.gltf
index: models/montana/golden_valley/index.yaml
anchor:
  lon: -108.93827958
  lat: 46.29447836
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000082ad122c0e3c5bc0e63c635fb22547401151f1240e3c5bc035289a07b0254740956c2bac0a3c5bc0291ebc1bb0254740d128b8b30a3c5bc0da328573b225474082ad122c0e3c5bc0e63c635fb2254740
  bbox:
  - -108.938365
  - 46.2944345
  - -108.9381514
  - 46.2945084
  index_anchor_offset_m: 1.81
---

# 07001293 — Lavina State Bank

101 Main St., lavina, Golden Valley County, Montana.

Status **finished**. GERS `0789a0cf-cac5-4038-82d1-bbba8975b407`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001293.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story wood frame building located on the corner of Main Street and First Avenue
- Narrow clapboard, highlighted by cornerboards and milled trims
- flat roof slopes gently from the front (east) elevation to the rear (west)
- painted a creamy tan, with darker tan cornerboards, trim, and sashes
- tall, narrow brick chimney pierces the roof near the southeast corner
- In 1938, a two-story addition extended the building to the west

## Footprint mismatch

Good fit: ML footprint rectangle 16.3x7.9m, east short front / north long side matches text+photos. Height mismatch only (see gaps).

## Gaps

- Overture height 4.26m rejected as too low for two tall stories; eave 6.9m/roof 7.0m/chimney total 8.5m by photo proportion, not surveyed
- Painted BANK OF LAVINA / lodge sign lettering omitted (blank sign panel)
- Historic exterior stair to second story (covered opening, staircase under construction in nomination) not modeled
- Interior Masonic/post-office features not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
