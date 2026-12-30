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
lon: -113.99591283157895
lat: 46.873232263157895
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
anchor:
  lon: -113.99591283157895
  lat: 46.873232263157895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000013000000bd81131bbd7f5cc0d8b38c79c26f4740fa4674cfba7f5cc0eb24b616c16f4740000ae4c8b97f5cc08a100d41c46f4740dd4a0a87b97f5cc0d1eae40cc56f4740b39d4a61b97f5cc0a1f07e81c56f4740efe94548b87f5cc0f33e8ee6c86f4740b829d489ba7f5cc0f80f3345ca6f4740419ab168ba7f5cc0519db3aaca6f47409f234d17bd7f5cc0448d9d4bcc6f47400a92883abd7f5cc01b84b9ddcb6f4740334d7dc5bf7f5cc0f0fed368cd6f4740dee929cdc17f5cc0115e7127c76f474043c6a354c27f5cc01e6e8786c56f474056f54df5bf7f5cc0e3e54416c46f47407a9d1e25c07f5cc0902fa182c36f4740ce70033ebf7f5cc079358af6c26f474022a3a8d8bd7f5cc00ee1f31ec26f47401ce67052bd7f5cc0a94995cdc16f4740bd81131bbd7f5cc0d8b38c79c26f4740
  bbox:
  - -113.996236
  - 46.8730801
  - -113.9956227
  - 46.8734561
  index_anchor_offset_m: 6.59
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
