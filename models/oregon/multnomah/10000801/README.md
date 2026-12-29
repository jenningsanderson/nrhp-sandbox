---
nrhp_ref: '10000801'
nrhp_refs_all:
- '10000801'
name: Visitors Information Center
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1020 SW Naito Parkway
gers_id: 1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37
status: finished
publishable: true
held_reason: null
lon: -122.6734659
lat: 45.5148942
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000801
  review: pipeline/manual-review/10000801-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/10000801.py
model_file: models/oregon/multnomah/models-by-gers/1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37.gltf
index: models/oregon/multnomah/index.yaml
---

# 10000801 — Visitors Information Center

1020 SW Naito Parkway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000801.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photos PDF not digitized; embedded exterior photos in Text PDF viewed (embedded-photo, not substitute)
- Pergola/garden shed approximated; pavilion heights from text/photos
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
