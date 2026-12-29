---
nrhp_ref: '91001558'
nrhp_refs_all:
- '91001558'
name: Cochran--Rice Farm Complex
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 993 N. Lane St.
gers_id: 24cc7692-cef7-4584-b7bf-b1e4d56cd1b2
status: finished
publishable: true
held_reason: null
lon: -123.05315787267757
lat: 43.80491866738647
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001558
  review: pipeline/manual-review/91001558-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges
    complex mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/91001558.py
model_file: models/oregon/lane/models-by-gers/24cc7692-cef7-4584-b7bf-b1e4d56cd1b2.gltf
index: models/oregon/lane/index.yaml
---

# 91001558 — Cochran--Rice Farm Complex

993 N. Lane St., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `24cc7692-cef7-4584-b7bf-b1e4d56cd1b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001558.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Oversize vs house plan labelled; complex barn/shed not modelled (main house only)

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges complex mass, needs rematch | Verdict: held
