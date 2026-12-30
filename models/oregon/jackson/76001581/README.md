---
nrhp_ref: '76001581'
nrhp_refs_all:
- '76001581'
name: Snowy Butte Flour Mill
state: oregon
county: Jackson
county_slug: jackson
city: Eagle Point
address: Off OR 62
gers_id: d5958252-6a27-4294-86a8-ed28275f25f3
status: finished
publishable: true
held_reason: null
lon: -122.7983236
lat: 42.4741479
eave_height_m: 11.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001581
  review: pipeline/manual-review/76001581-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/76001581.py
model_file: models/oregon/jackson/models-by-gers/d5958252-6a27-4294-86a8-ed28275f25f3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.79823988888887
  lat: 42.47415453333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000054837a4416b35ec0414c1d3faf3c4540617c879114b35ec034ac9800b23c4540b4a8f4b814b35ec0d4d17135b23c4540deb7109a13b35ec015e9d907b43c4540e3ca34f515b35ec090b6966eb73c45403a2f04ef1ab35ec0ca8b4cc0af3c4540f32c527218b35ec049b9a063ac3c45403c86c77e16b35ec0e8a4f78daf3c454054837a4416b35ec0414c1d3faf3c4540
  bbox:
  - -122.7985189
  - 42.4740109
  - -122.7980714
  - 42.4743479
  index_anchor_offset_m: 6.91
---

# 76001581 — Snowy Butte Flour Mill

Off OR 62, Eagle Point, Jackson County, Oregon.

Status **finished**. GERS `d5958252-6a27-4294-86a8-ed28275f25f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001581.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
