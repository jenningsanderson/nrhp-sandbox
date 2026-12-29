---
nrhp_ref: '87001245'
nrhp_refs_all:
- '87001245'
name: Nutting Rental
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: Carbon Ave.
gers_id: e4c8f929-c42a-404d-875f-68314cf1f7f4
status: finished
publishable: true
held_reason: null
lon: -108.91610271999997
lat: 45.294016199000055
eave_height_m: 3.25
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001245.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001245.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001245
  review: pipeline/manual-review/87001245-REVIEW.md
quality:
  verdict: legacy-review-publishable
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Legacy review verdict publishable in judge_summary; sculpting package verdict UNJUDGED (no JUDGE.md, no rubric scores). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint L-shape 15.6x9.1m/117m2 fits main+west ell+porch notch vs 752sqft+porches
    documented.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001245.py
model_file: models/montana/carbon/models-by-gers/e4c8f929-c42a-404d-875f-68314cf1f7f4.gltf
index: models/montana/carbon/index.yaml
---

# 87001245 — Nutting Rental

Carbon Ave., Bridger, Carbon County, Montana.

Status **finished**. GERS `e4c8f929-c42a-404d-875f-68314cf1f7f4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001245.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint L-shape 15.6x9.1m/117m2 fits main+west ell+porch notch vs 752sqft+porches documented.

## Gaps

- Main roof read as hip from single photo vs text 'gable roof' - labelled inference (cross-gable removed in indep review); stained door lights simplified; enclosed west porch as window row only

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
