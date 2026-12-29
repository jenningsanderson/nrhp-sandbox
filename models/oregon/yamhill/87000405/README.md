---
nrhp_ref: '87000405'
nrhp_refs_all:
- '87000405'
name: Rippey House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 533 Ash St.
gers_id: 086608f3-4735-48e0-9091-7a414ce70dd3
status: finished
publishable: true
held_reason: null
lon: -123.081839
lat: 45.222292
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000405
  review: pipeline/manual-review/87000405-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000405.py
model_file: models/oregon/yamhill/models-by-gers/086608f3-4735-48e0-9091-7a414ce70dd3.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000405 — Rippey House

533 Ash St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `086608f3-4735-48e0-9091-7a414ce70dd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000405.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
