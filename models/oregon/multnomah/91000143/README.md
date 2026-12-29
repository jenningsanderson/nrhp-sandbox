---
nrhp_ref: '91000143'
nrhp_refs_all:
- '91000143'
name: Ball--Ehrman House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2040 SW. Laurel St.
gers_id: 2012eda3-ac9d-4299-8905-5b8c0015bb48
status: finished
publishable: true
held_reason: null
lon: -122.6993016
lat: 45.5105461
eave_height_m: 5.1
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000143
  review: pipeline/manual-review/91000143-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000143.py
model_file: models/oregon/multnomah/models-by-gers/2012eda3-ac9d-4299-8905-5b8c0015bb48.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000143 — Ball--Ehrman House

2040 SW. Laurel St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2012eda3-ac9d-4299-8905-5b8c0015bb48`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000143.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Render1: east sweep read as huge wing, dormers misplaced - shrank sweep, east dormers to east end, view north front. Rolled eave approximated by 2-segment slope profile; ivy not modelled; east patio recess shown as sweep-down roof plane
- Garage SE is second contributing building outside footprint, not modelled

## Judge / review summary

independentReview: recorded (separate agent)
