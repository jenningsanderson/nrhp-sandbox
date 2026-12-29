---
nrhp_ref: '82003174'
nrhp_refs_all:
- '82003174'
name: Carnegie Public Library
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 335 N. Pattee St.
gers_id: 63e5741f-55b1-490e-9f64-642b0470e12b
status: finished
publishable: true
held_reason: null
lon: -113.9924083
lat: 46.8724694
eave_height_m: 9.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003174
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Major-ish: Overture OSM polygon 28.5x37m bbox irregular with SW jog = present Missoula
    Art Museum complex incl later expansion, not historic block alone. Model 20.0x14.5m rooted on long
    ESE edge (21.7m), depth WNW; SW jog/expansion left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003174.py
model_file: models/montana/missoula/models-by-gers/63e5741f-55b1-490e-9f64-642b0470e12b.gltf
index: models/montana/missoula/index.yaml
---

# 82003174 — Carnegie Public Library

335 N. Pattee St., Missoula, Missoula County, Montana.

Status **finished**. GERS `63e5741f-55b1-490e-9f64-642b0470e12b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003174.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- tripartite composition of three bays on the principal (east) facade
- central bay is a pedimented entry with granite stair
- doors are flanked by a pair of granite Doric columns
- pediment has a dentilated raking cornice
- principal story is of red brick with red mortar
- second story is a dark grey textured stucco with large smooth white stucco quoins

## Footprint mismatch

Major-ish: Overture OSM polygon 28.5x37m bbox irregular with SW jog = present Missoula Art Museum complex incl later expansion, not historic block alone. Model 20.0x14.5m rooted on long ESE edge (21.7m), depth WNW; SW jog/expansion left empty.

## Gaps

- Footprint is present museum complex incl later expansion/annex (SW jog); model is historic 1903/1913 block only, 20.0x14.5m on ESE edge.
- Hip ridge 11.2m by photo proportion; eave 9.0m Overture ML; manifest generic total 12.2m superseded.
- South/rear fenestration inferred from north photo + text; fire escape simplified.
- Second-story centre window over pediment inferred from symmetry/photo.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
