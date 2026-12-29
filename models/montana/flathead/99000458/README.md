---
nrhp_ref: '99000458'
nrhp_refs_all:
- '99000458'
name: Porter Ranch Barn
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: North Somers Rd.
gers_id: aea4c56e-8041-4e2d-add9-a6ad57fc9344
status: finished
publishable: true
held_reason: null
lon: -114.21041445999998
lat: 48.11162458800004
eave_height_m: 5.4
total_height_m: 13.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000458
  review: pipeline/manual-review/99000458-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 525m2 L-shape consistent w/ 95x65ft (574m2 gross); shed strip = E lean-to
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/99000458.py
model_file: models/montana/flathead/models-by-gers/aea4c56e-8041-4e2d-add9-a6ad57fc9344.gltf
index: models/montana/flathead/index.yaml
---

# 99000458 — Porter Ranch Barn

North Somers Rd., Kalispell, Flathead County, Montana.

Status **finished**. GERS `aea4c56e-8041-4e2d-add9-a6ad57fc9344`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000458.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 525m2 L-shape consistent w/ 95x65ft (574m2 gross); shed strip = E lean-to

## Gaps

- Cupola louver detail simplified
- Window counts approximated from text (15 small + 12 slit)

## Judge / review summary

independentReview: recorded (separate agent)
