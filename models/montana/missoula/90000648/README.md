---
nrhp_ref: '90000648'
nrhp_refs_all:
- '90000648'
- '90000661'
name: Independent Telephone Company Building
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 207 E. Main St.
gers_id: d9cbee4d-bf70-48ab-825d-a89ac5b52f12
status: finished
publishable: true
held_reason: null
lon: -113.99298281428571
lat: 46.870291214285714
eave_height_m: 13.48
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000648.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000648.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000648
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: OSM relation polygon 54.9x50.5m merges the block, not this building. Evidence
    form 10.5m wide x 19m deep on rotated grid (front facing SSW per caption) anchored with front plane
    on polygon SE street edge midpoint; exact segment along street uncertain and remainder left empty.
    ML height 13.48m rejected. Coordinator/GIS re-match needed; do not scale model to polygon.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000648.py
model_file: models/montana/missoula/models-by-gers/d9cbee4d-bf70-48ab-825d-a89ac5b52f12.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99298281428571
  lat: 46.870291214285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000200000007000000d3b0cee7927f5cc068cefa94636f4740654117c38b7f5cc0c3c9479c5f6f4740540a70308a7f5cc097f03ad1646f4740d8a9a8b0887f5cc0d9cb5b1a646f4740b5352218877f5cc0d0c831a3696f47409fee97aa8f7f5cc0b6d0df956e6f4740d3b0cee7927f5cc068cefa94636f474005000000943545db8c7f5cc0e5efde51636f47405d137761907f5cc0fcb5ab46656f4740286211c38e7f5cc0f3b281cf6a6f474071aab5308b7f5cc071ac8bdb686f4740943545db8c7f5cc0e5efde51636f4740
  bbox:
  - -113.9933414
  - 46.8701053
  - -113.9926205
  - 46.8705623
  index_anchor_offset_m: 15.77
---

# 90000648 — Independent Telephone Company Building

207 E. Main St., Missoula, Missoula County, Montana.

Status **finished**. GERS `d9cbee4d-bf70-48ab-825d-a89ac5b52f12`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000648.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story brick building with three front bays
- glazed brick and terra cotta front facade
- flat roof with centered terra cotta gabled pediment
- pilasters with Corinthian style terra cotta capitals
- centered arched doorway with terra cotta hood
- terra cotta panels with garland design

## Footprint mismatch

MAJOR: OSM relation polygon 54.9x50.5m merges the block, not this building. Evidence form 10.5m wide x 19m deep on rotated grid (front facing SSW per caption) anchored with front plane on polygon SE street edge midpoint; exact segment along street uncertain and remainder left empty. ML height 13.48m rejected. Coordinator/GIS re-match needed; do not scale model to polygon.

## Gaps

- Frieze/medallion lettering suggested with blocks, not literal text.
- Depth 19m, parapet 9.2m/pediment 10.6m by photo proportion; east window count inferred from text (modern metal windows + awnings).
- West party wall mostly blank per photo neighbour; exact segment along Main St uncertain (merged polygon).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
