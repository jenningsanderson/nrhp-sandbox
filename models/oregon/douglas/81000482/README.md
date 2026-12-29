---
nrhp_ref: '81000482'
nrhp_refs_all:
- '81000482'
name: Rice, Napoleon, House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 709 Kane St.
gers_id: f9b28743-124d-4455-804c-916b309d39ec
status: finished
publishable: true
held_reason: null
lon: -123.3430284
lat: 43.2063754
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000482
  review: pipeline/manual-review/81000482-REVIEW.md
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
source_script: pipeline/manual/81000482.py
model_file: models/oregon/douglas/models-by-gers/f9b28743-124d-4455-804c-916b309d39ec.gltf
index: models/oregon/douglas/index.yaml
---

# 81000482 — Rice, Napoleon, House

709 Kane St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `f9b28743-124d-4455-804c-916b309d39ec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000482.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
