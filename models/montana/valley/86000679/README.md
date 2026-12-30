---
nrhp_ref: '86000679'
nrhp_refs_all:
- '86000679'
name: US Post Office and Courthouse--Glasgow Main
state: montana
county: Valley
county_slug: valley
city: Glasgow
address: 605 Second Ave. S
gers_id: 18ff148e-f350-46ea-ae3d-f4213d99135f
status: finished
publishable: true
held_reason: null
lon: -106.63873878333334
lat: 48.194430716666666
eave_height_m: 9.6
total_height_m: 17.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000679.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000679.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000679
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint rectangle 28.33x19.06m (extra collinear point on front edge) fits
    main block, used as-is, front NE edge; rear mail platform and fire escape extend beyond polygon per
    text.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000679.py
model_file: models/montana/valley/models-by-gers/18ff148e-f350-46ea-ae3d-f4213d99135f.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.63873878333334
  lat: 48.194430716666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000060000004a73d0cae2a85ac0e3cc6559e61848404ae0c5b1e4a85ac0b6d03a4fe1184840110b6b19dfa85ac07130e58ddd184840473e0a32dda85ac09e2c1098e21848408797f100e0a85ac0ea7b687ae41848404a73d0cae2a85ac0e3cc6559e6184840
  bbox:
  - -106.6389584
  - 48.1942613
  - -106.6385007
  - 48.1945297
  index_anchor_offset_m: 3.95
---

# 86000679 — US Post Office and Courthouse--Glasgow Main

605 Second Ave. S, Glasgow, Valley County, Montana.

Status **finished**. GERS `18ff148e-f350-46ea-ae3d-f4213d99135f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000679.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three stories in height with a full basement
- faced with buff-colored brick
- exemplified the Starved Classicism design style
- The roof is flat, built-up tar composition
- central section of the facade is defined by recessing it slightly from the end wings
- Four flat, fluted piers

## Footprint mismatch

Minor: footprint rectangle 28.33x19.06m (extra collinear point on front edge) fits main block, used as-is, front NE edge; rear mail platform and fire escape extend beyond polygon per text.

## Gaps

- Cornice height 14.9m by photo proportion; manifest 9.6m overture-floors rejected as too low
- Rear elevation not photographed; built from text only; fire escape simplified
- Inscription band blank, no lettering; fluting suggested by groove strips

## Judge / review summary

_No judge/review summary recorded in index.yaml._
