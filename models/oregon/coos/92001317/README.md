---
nrhp_ref: '92001317'
nrhp_refs_all:
- '92001317'
name: Cary, Leo J., House
state: oregon
county: Coos
county_slug: coos
city: Coquille
address: 572 E. First St.
gers_id: 96845816-857b-4e82-894a-04cd1a38d109
status: finished
publishable: true
held_reason: null
lon: -124.18301747999999
lat: 43.17507692
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001317
  review: pipeline/manual-review/92001317-REVIEW.md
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
source_script: pipeline/manual/92001317.py
model_file: models/oregon/coos/models-by-gers/96845816-857b-4e82-894a-04cd1a38d109.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.18301747999999
  lat: 43.17507692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000090b6966eb70b5fc02b9034136796454091ed7c3fb50b5fc02b9034136796454091ed7c3fb50b5fc0c34252b06b96454090b6966eb70b5fc0c34252b06b96454090b6966eb70b5fc02b90341367964540
  bbox:
  - -124.1830708
  - 43.1750206
  - -124.1829375
  - 43.1751614
  index_anchor_offset_m: 1.9
---

# 92001317 — Cary, Leo J., House

572 E. First St., Coquille, Coos County, Oregon.

Status **finished**. GERS `96845816-857b-4e82-894a-04cd1a38d109`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001317.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
