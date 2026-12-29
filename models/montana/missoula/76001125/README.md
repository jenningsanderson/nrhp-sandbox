---
nrhp_ref: '76001125'
nrhp_refs_all:
- '76001125'
name: Missoula County Courthouse
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 220 W. Broadway
gers_id: 5c0b0e80-1995-40a3-9f47-f2c8969a2c0c
status: finished
publishable: true
held_reason: null
lon: -113.9959132
lat: 46.8732919
eave_height_m: 8.45
total_height_m: 20.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001125
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/76001125.py
model_file: models/montana/missoula/models-by-gers/5c0b0e80-1995-40a3-9f47-f2c8969a2c0c.gltf
index: models/montana/missoula/index.yaml
---

# 76001125 — Missoula County Courthouse

220 W. Broadway, Missoula, Missoula County, Montana.

Status **finished**. GERS `5c0b0e80-1995-40a3-9f47-f2c8969a2c0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- neo-classical sandstone structure is two stories on elevated basement
- exterior walls are of native sandstone
- base and piers are heavily rusticated and three feet thick
- main or south facade differs from the other facades by having a portico of a pediment supported by paired Ionic columns
- other facades have slightly projecting pediments supported by rusticated piers and single columns
- east and west facades have concrete balconies

## Gaps

- 1966 north addition (photo p.3) is outside the footprint and not modeled; only the 1908-10 courthouse is sculpted
- Bay counts on N/W facades mirrored from S/E photo evidence (inference)
- Cornice/tower heights by photo proportion; Overture ML 8.45m rejected as too low for basement + two tall stories + giant order, flagged
- Interior rotunda/dome, Paxson murals not modeled (exterior model)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
