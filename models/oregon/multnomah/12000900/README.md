---
nrhp_ref: '12000900'
nrhp_refs_all:
- '12000900'
name: Rose City Golf Clubhouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2200 NE 71st Ave.
gers_id: 6b6270fd-6780-4e46-9aeb-96ac7bcfdefa
status: finished
publishable: true
held_reason: null
lon: -122.5899617
lat: 45.5380659
eave_height_m: 4.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000900
  review: pipeline/manual-review/12000900-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: shingle upper cladding over brick ground floor (embedded
    photos), extra dormers, large chimney retained, azimuth to front gable'
sculpt: sculpt.py
source_script: pipeline/manual/12000900.py
model_file: models/oregon/multnomah/models-by-gers/6b6270fd-6780-4e46-9aeb-96ac7bcfdefa.gltf
index: models/oregon/multnomah/index.yaml
---

# 12000900 — Rose City Golf Clubhouse

2200 NE 71st Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6b6270fd-6780-4e46-9aeb-96ac7bcfdefa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000900.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: shingle upper cladding over brick ground floor (embedded photos), extra dormers, large chimney retained, azimuth to front gable
