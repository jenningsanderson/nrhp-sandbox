---
nrhp_ref: '88001290'
nrhp_refs_all:
- '88001290'
name: null
state: montana
county: Ravalli
county_slug: ravalli
city: null
address: null
gers_id: 58d18cca-e7f0-424d-aa71-374a950ad787
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001290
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
source_script: pipeline/manual/88001290.py
model_file: models/montana/ravalli/models-by-gers/58d18cca-e7f0-424d-aa71-374a950ad787.gltf
index: models/montana/ravalli/index.yaml
---

# 88001290 — NRHP building

Ravalli County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `58d18cca-e7f0-424d-aa71-374a950ad787`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001290.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT OVERSIZE: 343m2/33.5m merged polygon vs single house; main/southern mass split inferred, needs match review
- Southern mass is lean-to/outbuildings in footprint, not historic house; proportions inferred from photo
- Turned columns/brackets simplified to posts; no chimney in text/photo, none modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
