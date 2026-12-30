---
nrhp_ref: '96001599'
nrhp_refs_all:
- '96001599'
name: Alberton School
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: 216 Railroad St.
gers_id: 4da67d00-e04a-4201-8af0-bfac43f9bf81
status: finished
publishable: true
held_reason: null
lon: -114.4814665
lat: 47.004781344444446
eave_height_m: 6.19
total_height_m: 12.06
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001599.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001599.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001599
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint (63x35.3m in local uv) merges historic school with SW 1957 gymnasium/connector
    block. Historic school is NE block (32.3m SE front x 23.7m deep, uv u2.3..34.6 v-8.8..14.9); modeled
    only that block, gym portion left empty. Gym is non-contributing per S7.
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/96001599.py
model_file: models/montana/mineral/models-by-gers/4da67d00-e04a-4201-8af0-bfac43f9bf81.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.4814665
  lat: 47.004781344444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000d6935401d29e5cc0816e79f6a6804740159f4cedd69e5cc0d11a289595804740c58d5bcccf9e5cc08c7ad2d3918047408b64d9ddcd9e5cc0ff9254a698804740e9f3acffce9e5cc0cfc6003f99804740f06e6589ce9e5cc05776c1e09a8047400133dfc1cf9e5cc04b242c859b804740f6d5b03acd9e5cc0ffaf3a72a4804740d6935401d29e5cc0816e79f6a6804740
  bbox:
  - -114.4818681
  - 47.0044503
  - -114.4812762
  - 47.0050953
  index_anchor_offset_m: 11.9
---

# 96001599 — Alberton School

216 Railroad St., Alberton, Mineral County, Montana.

Status **finished**. GERS `4da67d00-e04a-4201-8af0-bfac43f9bf81`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001599.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2 1/2-story school building
- frame construction with a red brick veneer
- rectangular mass is organized into three bays
- daylight basement level of poured concrete
- large brick chimney in the north end
- covered with a flat, built-up roof

## Footprint mismatch

Footprint (63x35.3m in local uv) merges historic school with SW 1957 gymnasium/connector block. Historic school is NE block (32.3m SE front x 23.7m deep, uv u2.3..34.6 v-8.8..14.9); modeled only that block, gym portion left empty. Gym is non-contributing per S7.

## Gaps

- Overture ML height 6.19m rejected: daylight basement + 2 tall classroom floors + frieze/parapet = 9.9m parapet, 11.55m pediment, 12.06m chimney by photo proportion
- Rear fenestration inferred (no rear photo); gym junction on SW/rear not modeled
- Sign band above entry modeled without lettering; window groups counted from p.1 (5/4/5 front)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
