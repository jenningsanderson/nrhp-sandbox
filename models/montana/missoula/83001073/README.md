---
nrhp_ref: '83001073'
nrhp_refs_all:
- '83001073'
name: Keith, John M., House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 1110 Gerald Ave.
gers_id: b4a0aa36-44a2-448d-9e21-c104dec297c3
status: finished
publishable: true
held_reason: null
lon: -113.9952395
lat: 46.86074851
eave_height_m: 6.19
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001073
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'Footprint decomposition is interpretation: OSM 28.1x27.0m polygon split into main
    block, east kitchen wing, west entry/sun-porch terrace and north porte cochere, matching the four
    protrusions to Section 7 elements. If east/north protrusions include later fraternity additions, massing
    there is overstated. Overture ML height 6.19m rejected as too low for 2.5 stories; eave 7.6m by photo
    proportion.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001073.py
model_file: models/montana/missoula/models-by-gers/b4a0aa36-44a2-448d-9e21-c104dec297c3.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9952395
  lat: 46.86074851
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000014000000a4479dcab37f5cc0243c461e2d6e47409d9b36e3b47f5cc066fdc11b2d6e4740df5cb2e0b47f5cc0b5e8f8c32a6e4740920abec4b37f5cc073277dc62a6e47409e2ba5c2b37f5cc0159b45de286e474047938b31b07f5cc0e516a9e6286e474011f3f631b07f5cc04adc195c296e4740f4df83d7ae7f5cc0091b9e5e296e47405f20add6ae7f5cc0c79ba15d2a6e4740dc9db5dbae7f5cc01904560e2d6e474005172b6ab07f5cc0c505fb0a2d6e4740c455af6cb07f5cc071b9b0242f6e4740a5677a89b17f5cc0b27a2c222f6e4740ed44ee8eb17f5cc0d6da45e22f6e47409946938bb17f5cc0bddaf6e2306e474087ec7200b37f5cc06adc9bdf306e4740f22c9cffb27f5cc0ac5b98e02f6e47405d6dc5feb27f5cc0a06b5f402f6e47409826b6ccb37f5cc077ecb13e2f6e4740a4479dcab37f5cc0243c461e2d6e4740
  bbox:
  - -113.9954155
  - 46.8606222
  - -113.9950463
  - 46.8608669
  index_anchor_offset_m: 3.76
---

# 83001073 — Keith, John M., House

1110 Gerald Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `b4a0aa36-44a2-448d-9e21-c104dec297c3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001073.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and one-half story masonry residence
- rectangular with a rear kitchen wing, a large sun porch with no roof, a detailed entry porch on the main (west) facade with a sun deck above, and a porte cochere on the north facade
- low sloped hip roofs with terra cotta tile roofing and wide overhangs
- Chimneys are capped with terra cotta tile hip roofs with wide overhangs
- high-fired brick with high iron content giving a brown-rust color
- granite string course at the sill of the second floor windows

## Footprint mismatch

Footprint decomposition is interpretation: OSM 28.1x27.0m polygon split into main block, east kitchen wing, west entry/sun-porch terrace and north porte cochere, matching the four protrusions to Section 7 elements. If east/north protrusions include later fraternity additions, massing there is overstated. Overture ML height 6.19m rejected as too low for 2.5 stories; eave 7.6m by photo proportion.

## Gaps

- Single photo heavily obscured by conifers; bay counts estimated, unseen elevations inferred
- Heights by photo proportion; ML height rejected and flagged
- Dormer presence/positions inferred for 2.5th story, not clearly visible in photo
- Sun porch vs entry porch split on west terrace is interpretation of text+footprint

## Judge / review summary

_No judge/review summary recorded in index.yaml._
