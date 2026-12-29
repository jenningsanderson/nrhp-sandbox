---
nrhp_ref: '83001078'
nrhp_refs_all:
- '83001078'
name: Antelope Stage Station
state: montana
county: Yellowstone
county_slug: yellowstone
city: Broadview
address: E of Broadview
gers_id: 50e661fa-2b5b-42b5-9ac2-647c69b8e947
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001078
  review: pipeline/manual-review/83001078-REVIEW.md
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
source_script: pipeline/manual/83001078.py
model_file: models/montana/yellowstone/models-by-gers/50e661fa-2b5b-42b5-9ac2-647c69b8e947.gltf
index: models/montana/yellowstone/index.yaml
---

# 83001078 — Antelope Stage Station

E of Broadview, Broadview, Yellowstone County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `50e661fa-2b5b-42b5-9ac2-647c69b8e947`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: 24.8x12.9m rectangle (321m2) vs nomination T-plan 36x18ft + 22x18ft stem (~94m2); T-plan not recoverable from polygon
- cross-gable stem approximated over west third; footprint itself held (see independentReview)
- log/chinking texture not modeled, color only

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/83001078-REVIEW.md`._
