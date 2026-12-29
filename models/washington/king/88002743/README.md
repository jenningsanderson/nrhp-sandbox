---
nrhp_ref: '88002743'
nrhp_refs_all:
- '88002743'
name: Boeing, William E., House
state: washington
county: King
county_slug: king
city: Highlands
address: Huckleberry Ln.
gers_id: 6e278c58-bf12-4854-8b40-97a236286b39
status: finished
publishable: true
held_reason: null
lon: -122.3729426
lat: 47.7470498
eave_height_m: 8.7
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002743
  review: pipeline/manual-review/88002743-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/88002743.py
model_file: models/washington/king/models-by-gers/6e278c58-bf12-4854-8b40-97a236286b39.gltf
index: models/washington/king/index.yaml
---

# 88002743 — Boeing, William E., House

Huckleberry Ln., Highlands, King County, Washington.

Status **finished**. GERS `6e278c58-bf12-4854-8b40-97a236286b39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88002743.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage/gatehouse contributing but outside footprint, not modelled
- Overture height 7.0m ML low vs 2-story+hip; eave inferred
- North bluff elevation simplified

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
