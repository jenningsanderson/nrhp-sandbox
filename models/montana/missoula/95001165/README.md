---
nrhp_ref: '95001165'
nrhp_refs_all:
- '95001165'
name: Stark School
state: montana
county: Missoula
county_slug: missoula
city: Huson
address: Ninemile Rd., Ninemile Valley
gers_id: b205ea17-177e-4d03-a560-d255f29319f0
status: finished
publishable: true
held_reason: null
lon: -114.49188767142857
lat: 47.118708842857146
eave_height_m: 4.94
total_height_m: 11.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001165
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor/moderate: footprint SW edge steps in 1.45m SE of centre, but photos show
    symmetric central projecting entry bay with both wings recessed; modeled symmetric evidence form within
    footprint extremes (main depth 13.65m + bay to SW extreme). Outhouses outside footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95001165.py
model_file: models/montana/missoula/models-by-gers/b205ea17-177e-4d03-a560-d255f29319f0.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.49188767142857
  lat: 47.118708842857146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000d3799e897a9f5cc065952ded2f8f4740f88667ae789f5cc045420015338f47407fa6b9707b9f5cc067823c16368f4740de60037d7d9f5cc063ff869a328f474038f7578f7b9f5cc0b84bd180308f4740b52f455e7b9f5cc0db21b4d4308f4740d3799e897a9f5cc065952ded2f8f4740
  bbox:
  - -114.4920342
  - 47.1186501
  - -114.4917408
  - 47.1188381
  index_anchor_offset_m: 3.34
---

# 95001165 — Stark School

Ninemile Rd., Ninemile Valley, Huson, Missoula County, Montana.

Status **finished**. GERS `b205ea17-177e-4d03-a560-d255f29319f0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001165.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one and a half story building with a basement
- main facade facing southwest
- foundation is constructed of a mix of quarried and native field stone
- forms the first four feet of the building walls
- frame, covered in clapboard in the craftsman style
- dome design of the enclosed bell tower appears unique

## Footprint mismatch

Minor/moderate: footprint SW edge steps in 1.45m SE of centre, but photos show symmetric central projecting entry bay with both wings recessed; modeled symmetric evidence form within footprint extremes (main depth 13.65m + bay to SW extreme). Outhouses outside footprint.

## Gaps

- Two contributing outhouses (photo p.11) not in footprint and not modeled.
- Tower dome/finial height by photo proportion; manifest total12.56 rejected.
- Basement window counts from photos pp.3,5,9; NE back windows inferred sparse from p.7 blank elevation.
- Entry door altered 1985 (text); modeled double door with dark glazed panels per photo p.1.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
