---
nrhp_ref: '93001501'
nrhp_refs_all:
- '93001501'
name: Lewthwaite--Moffatt House
state: oregon
county: Clackamas
county_slug: clackamas
city: West Linn
address: 4891 Willamette Falls Dr.
gers_id: f8f52dc6-6377-4114-b41e-ccebcd683021
status: finished
publishable: true
held_reason: null
lon: -122.61214413125
lat: 45.360038775
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001501.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001501.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001501
  review: pipeline/manual-review/93001501-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001501.py
model_file: models/oregon/clackamas/models-by-gers/f8f52dc6-6377-4114-b41e-ccebcd683021.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.61214413125
  lat: 45.360038775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000010000000b46f93f62ba75ec0ed6c7eb218ae464007b309302ca75ec0416bd9b518ae46401eaa84822da75ec0cf81e50819ae4640302c7fbe2da75ec07151d26817ae4640a1b316b02ea75ec0e2f20ea617ae4640e803b80f2fa75ec0c66f0a2b15ae4640d0db8e5f2ea75ec084807c0915ae4640b9b0c9752ea75ec0ae47e17a14ae4640839d071c2ea75ec00d501a6a14ae4640cb7a7b212ea75ec03140a20914ae46401ed896a62da75ec026f4442113ae46405ac5d10b2da75ec0bb8509fe12ae46405adf76572ca75ec0b50a517413ae464066e954432ca75ec0c689af7614ae464084752d6b2ca75ec001744ea214ae4640b46f93f62ba75ec0ed6c7eb218ae4640
  bbox:
  - -122.6122474
  - 45.3599546
  - -122.6120583
  - 45.360139
  index_anchor_offset_m: 2.04
---

# 93001501 — Lewthwaite--Moffatt House

4891 Willamette Falls Dr., West Linn, Clackamas County, Oregon.

Status **finished**. GERS `f8f52dc6-6377-4114-b41e-ccebcd683021`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001501.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
