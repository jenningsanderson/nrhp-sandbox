---
nrhp_ref: '80003333'
nrhp_refs_all:
- '80003333'
name: First Congregational Church
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 492 E. 13th Ave.
gers_id: 096fd26b-b855-426d-a1d1-1b47e11c5b7d
status: finished
publishable: true
held_reason: null
lon: -123.0855254
lat: 44.0452515
eave_height_m: 9
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003333
  review: pipeline/manual-review/80003333-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003333.py
model_file: models/oregon/lane/models-by-gers/096fd26b-b855-426d-a1d1-1b47e11c5b7d.gltf
index: models/oregon/lane/index.yaml
---

# 80003333 — First Congregational Church

492 E. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `096fd26b-b855-426d-a1d1-1b47e11c5b7d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003333.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
