---
nrhp_ref: '74001705'
nrhp_refs_all:
- '74001705'
name: Vista House
state: oregon
county: Multnomah
county_slug: multnomah
city: Crown Point
address: Columbia River Scenic Hwy.
gers_id: 784242e2-2d87-4ad6-8359-e86cb176c35b
status: finished
publishable: true
held_reason: null
lon: -122.24437461111113
lat: 45.53957431111111
eave_height_m: 10.6
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001705
  review: pipeline/manual-review/74001705-REVIEW.md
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
source_script: pipeline/manual/74001705.py
model_file: models/oregon/multnomah/models-by-gers/784242e2-2d87-4ad6-8359-e86cb176c35b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.24437461111113
  lat: 45.53957431111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000127d8857a38f5ec002f04fa912c546400bff3394a48f5ec0a3b9049612c546408274b169a58f5ec0e5dcdc4e11c546406a1bda5ba58f5ec0ecb9f1930fc54640ca0fa672a48f5ec05e8f78680ec546409bed6536a38f5ec0bdc5c37b0ec546405a187d60a28f5ec07ba2ebc20fc546407171546ea28f5ec074c5d67d11c54640127d8857a38f5ec002f04fa912c54640
  bbox:
  - -122.244471
  - 45.5395022
  - -122.2442857
  - 45.539632
  index_anchor_offset_m: 0.85
---

# 74001705 — Vista House

Columbia River Scenic Hwy., Crown Point, Multnomah County, Oregon.

Status **finished**. GERS `784242e2-2d87-4ad6-8359-e86cb176c35b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001705.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
