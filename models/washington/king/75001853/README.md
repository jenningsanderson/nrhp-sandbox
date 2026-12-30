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
lon: -122.34693748
lat: 47.61401716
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
anchor:
  lon: -122.34693748
  lat: 47.61401716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a550717731965ec0280cca349ace4740692fec7a33965ec02d1fee8f9cce47401980fc5b38965ec043a8f7f994ce474055a1815836965ec03e95d39e92ce4740a550717731965ec0280cca349ace4740
  bbox:
  - -122.3471899
  - 47.6138495
  - -122.3467692
  - 47.6141529
  index_anchor_offset_m: 0.0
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
