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
lon: -113.99245822727272
lat: 46.87238287272728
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
anchor:
  lon: -113.99245822727272
  lat: 46.87238287272728
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000b0000003ec0a442867f5cc014927131ab6f4740a9595650877f5cc0fdffeed3a76f47400a12dbdd837f5cc070c108d0a56f47400a5a924d837f5cc00adcba9ba76f4740347a7fcd837f5cc05d363ae7a76f4740c9af1f62837f5cc0264b523ea96f4740939c5d08837f5cc01be54f0aa96f47408209922d817f5cc018714bf5ae6f474027fad74d847f5cc017c737cab06f47406e162f16867f5cc00e5f7017ab6f47403ec0a442867f5cc014927131ab6f4740
  bbox:
  - -113.9926339
  - 46.8722477
  - -113.9922594
  - 46.8725827
  index_anchor_offset_m: 10.29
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
