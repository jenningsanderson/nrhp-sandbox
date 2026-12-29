---
nrhp_ref: '75001853'
nrhp_refs_all:
- '75001853'
name: Barnes Building
state: washington
county: King
county_slug: king
city: Seattle
address: 2320--2322 1st Ave.
gers_id: e7eab61e-2af8-48af-be5a-456961ef47d0
status: finished
publishable: true
held_reason: null
lon: -122.3469375
lat: 47.6140172
eave_height_m: 17.5
total_height_m: 20.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001853.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001853.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001853
  review: pipeline/manual-review/75001853-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/75001853.py
model_file: models/washington/king/models-by-gers/e7eab61e-2af8-48af-be5a-456961ef47d0.gltf
index: models/washington/king/index.yaml
---

# 75001853 — Barnes Building

2320--2322 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `e7eab61e-2af8-48af-be5a-456961ef47d0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001853.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 28.8m rejected vs 4-story text/photo proportions; eave inferred 17.5m
- Match provisional low-confidence (name exact, NRHP point 63.9m off); footprint 12.2x34m plausible vs Bell adjacency
- Rear/party-wall elevations undocumented, plain inferred

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
