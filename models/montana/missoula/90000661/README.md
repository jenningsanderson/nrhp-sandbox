---
nrhp_ref: '90000661'
nrhp_refs_all:
- '90000648'
- '90000661'
name: Hellgate Lodge 383 BPOE
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 120 N. Pattee St.
gers_id: d9cbee4d-bf70-48ab-825d-a89ac5b52f12
status: finished
publishable: true
held_reason: null
lon: -113.99298281428571
lat: 46.870291214285714
eave_height_m: 13.48
total_height_m: 14.78
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000661.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000661.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000661
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM polygon is a 55x51m rotated hexagon covering the whole block
    including neighbouring buildings, not the square lodge. Model is 29m (Front St) x 27m (Pattee St)
    placed at polygon SW corner (Front/Pattee intersection) aligned to its perpendicular street edges;
    remainder of polygon left empty.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000661.py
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

# 90000661 — Hellgate Lodge 383 BPOE

120 N. Pattee St., Missoula, Missoula County, Montana.

Status **finished**. GERS `d9cbee4d-bf70-48ab-825d-a89ac5b52f12`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000661.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- square, three-story brick and terra cotta building with a flat roof
- dentilated terra cotta cornice
- polychrome brick quoined corners
- recessed, arcaded gallery with monumental gallery columns above a large, recessed entryway
- centered ornamental parapet with "BPOE" written across it
- massive Ionic style, fluted columns

## Footprint mismatch

MAJOR: Overture/OSM polygon is a 55x51m rotated hexagon covering the whole block including neighbouring buildings, not the square lodge. Model is 29m (Front St) x 27m (Pattee St) placed at polygon SW corner (Front/Pattee intersection) aligned to its perpendicular street edges; remainder of polygon left empty.

## Gaps

- East/rear facade unseen; regular window grid inferred.
- South bay count 6 from photo p.1; ground-floor south openings partly obscured, inferred regular.
- BPOE parapet lettering and ELKS sign lettering modeled as blank panels (no lettering rule).
- Building plan size 29x27m estimated from photo proportions + street frontages; text says only 'square'.
- Cornice 12.55m/parapet ~13.5m retaining Overture height 13.48m; crest to 14.78m estimated.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
