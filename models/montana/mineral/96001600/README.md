---
nrhp_ref: '96001600'
nrhp_refs_all:
- '96001600'
name: Bestwick's Market
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: Railroad St., E of jct. with I-90
gers_id: 840fedb8-684a-4b15-bf1b-0986a3533ff1
status: finished
publishable: true
held_reason: null
lon: -114.47770293499997
lat: 47.00364742600004
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001600
  review: pipeline/manual-review/96001600-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'True'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001600.py
model_file: models/montana/mineral/models-by-gers/840fedb8-684a-4b15-bf1b-0986a3533ff1.gltf
index: models/montana/mineral/index.yaml
---

# 96001600 — Bestwick's Market

Railroad St., E of jct. with I-90, Alberton, Mineral County, Montana.

Status **finished**. GERS `840fedb8-684a-4b15-bf1b-0986a3533ff1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001600.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- Overture footprint covers only original 2-story western block; lower eastern false-front additions (photos) absent from polygon, not modeled
- shutters/signage not modeled
- awning is non-historic per nomination, modeled as seen in photos

## Judge / review summary

independentReview: recorded (separate agent)
