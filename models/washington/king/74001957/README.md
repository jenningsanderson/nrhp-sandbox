---
nrhp_ref: '74001957'
nrhp_refs_all:
- '74001957'
name: Bell Apartments
state: washington
county: King
county_slug: king
city: Seattle
address: 2326 1st Ave.
gers_id: 67a90057-09ef-4ddd-bad5-a78a7fca5f5a
status: finished
publishable: true
held_reason: null
lon: -122.3472254
lat: 47.6141153
eave_height_m: 18.0
total_height_m: 22.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001957.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001957.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001957
  review: pipeline/manual-review/74001957-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/74001957.py
model_file: models/washington/king/models-by-gers/67a90057-09ef-4ddd-bad5-a78a7fca5f5a.gltf
index: models/washington/king/index.yaml
---

# 74001957 — Bell Apartments

2326 1st Ave., Seattle, King County, Washington.

Status **finished**. GERS `67a90057-09ef-4ddd-bad5-a78a7fca5f5a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001957.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture height 29.1m/floors5 rejected vs 4-story text; eave inferred 18m
- Side/rear elevations undocumented, plain arched rows inferred

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
