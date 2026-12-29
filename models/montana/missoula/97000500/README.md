---
nrhp_ref: '97000500'
nrhp_refs_all:
- '97000500'
name: Lincoln School
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 1209 Lolo St.
gers_id: ab9775ea-e62b-427b-a6da-7f36f1e5b736
status: finished
publishable: true
held_reason: null
lon: -113.96681
lat: 46.8844536
eave_height_m: 5.45
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000500.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000500.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000500
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: stepped 28.6x14.3m footprint used as-is for walls; entrance porch, exit
    stair and lean-to project beyond polygon as in photos. Front north per photo captions (front faces
    north).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97000500.py
model_file: models/montana/missoula/models-by-gers/ab9775ea-e62b-427b-a6da-7f36f1e5b736.gltf
index: models/montana/missoula/index.yaml
---

# 97000500 — Lincoln School

1209 Lolo St., Missoula, Missoula County, Montana.

Status **finished**. GERS `ab9775ea-e62b-427b-a6da-7f36f1e5b736`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000500.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one and a half story, five-room brick and stone building
- half-basement is constructed of coursed rubble stone with the top used as a water table
- pitched-gable, asphalt shingled roof has an intersecting pitched-gable dormer and a hipped roof cupola
- roof has exposed rafters and the gable ends are supported by wood brackets
- gable ends are stucco
- walls of the main story are a common bond, yellow-brown brick

## Footprint mismatch

Minor: stepped 28.6x14.3m footprint used as-is for walls; entrance porch, exit stair and lean-to project beyond polygon as in photos. Front north per photo captions (front faces north).

## Gaps

- Overture total 12.47m rejected: ridge 8.9/cupola 10.6m by photo proportion; eave 5.6 ~ Overture 5.45 retained
- Name lettering on porch frieze omitted: blank frieze
- Stone basement is trim-toned geometry, not coursed-rubble texture
- Interior classroom layout not modeled; some rear fenestration inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
