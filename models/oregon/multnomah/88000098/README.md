---
nrhp_ref: '88000098'
nrhp_refs_all:
- '88000098'
name: Campbell Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 530 NW Twenty-third Ave.
gers_id: 0a7700d6-2337-461f-820b-e59a5dd5935a
status: finished
publishable: true
held_reason: null
lon: -122.6982094
lat: 45.526731
eave_height_m: 14
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000098
  review: pipeline/manual-review/88000098-REVIEW.md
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
source_script: pipeline/manual/88000098.py
model_file: models/oregon/multnomah/models-by-gers/0a7700d6-2337-461f-820b-e59a5dd5935a.gltf
index: models/oregon/multnomah/index.yaml
---

# 88000098 — Campbell Hotel

530 NW Twenty-third Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0a7700d6-2337-461f-820b-e59a5dd5935a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
