---
nrhp_ref: '90001597'
nrhp_refs_all:
- '90001597'
name: Peters, A. V., House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1611 Lincoln St.
gers_id: 651c6ad9-78d2-441a-982d-0adb0aa1d259
status: finished
publishable: true
held_reason: null
lon: -123.09676901818183
lat: 44.042128627272724
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001597
  review: pipeline/manual-review/90001597-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001597.py
model_file: models/oregon/lane/models-by-gers/651c6ad9-78d2-441a-982d-0adb0aa1d259.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09676901818183
  lat: 44.042128627272724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000001060ec1832c65ec0436271ee6505464028fede5c32c65ec0d82148ef65054640e63c635f32c65ec08ba4dde8630546404ba6af8c32c65ec02064b4e9630546400ae5338f32c65ec0e6513b0d62054640ac2aea8230c65ec069d432086205464082ab3c8130c65ec08010c9906305464053ce177b2fc65ec0c1d1448e6305464000d0bc772fc65ec08a84002a660546404600811832c65ec03181b630660546401060ec1832c65ec0436271ee65054640
  bbox:
  - -123.0968359
  - 44.0420542
  - -123.0966472
  - 44.0421811
  index_anchor_offset_m: 3.06
---

# 90001597 — Peters, A. V., House

1611 Lincoln St., Eugene, Lane County, Oregon.

Status **finished**. GERS `651c6ad9-78d2-441a-982d-0adb0aa1d259`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001597.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
