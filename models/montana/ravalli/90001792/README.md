---
nrhp_ref: '90001792'
nrhp_refs_all:
- '90001792'
name: null
state: montana
county: Ravalli
county_slug: ravalli
city: null
address: null
gers_id: b04da4e4-4898-45c8-bf12-676c8cabee4d
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001792.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001792.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001792
quality:
  verdict: held
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'True'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90001792.py
model_file: models/montana/ravalli/models-by-gers/b04da4e4-4898-45c8-bf12-676c8cabee4d.gltf
index: models/montana/ravalli/index.yaml
---

# 90001792 — NRHP building

Ravalli County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `b04da4e4-4898-45c8-bf12-676c8cabee4d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001792.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: 28m2 matched footprint vs 60x24ft (134m2) nomination -- match needs review, model HELD
- T-plan, full 22x12ft deck and 60ft length cannot fit matched footprint; features shown at footprint scale only
- Exposed rafter tails and log coursing not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
