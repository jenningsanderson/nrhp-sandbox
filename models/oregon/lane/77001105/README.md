---
nrhp_ref: '77001105'
nrhp_refs_all:
- '77001105'
name: Palace Hotel
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 488 Willamette St.
gers_id: 45866905-37ff-40ab-b090-e882a1cda71d
status: finished
publishable: true
held_reason: null
lon: -123.0930403
lat: 44.0545348
eave_height_m: 10
total_height_m: 13
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001105
  review: pipeline/manual-review/77001105-REVIEW.md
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
source_script: pipeline/manual/77001105.py
model_file: models/oregon/lane/models-by-gers/45866905-37ff-40ab-b090-e882a1cda71d.gltf
index: models/oregon/lane/index.yaml
---

# 77001105 — Palace Hotel

488 Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `45866905-37ff-40ab-b090-e882a1cda71d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001105.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
