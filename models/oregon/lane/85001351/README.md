---
nrhp_ref: '85001351'
nrhp_refs_all:
- '85001351'
name: Johnson Hall
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: E. 13th between University and Kincaid Sts.
gers_id: 8a79b5d4-c954-45db-b8ac-bb4a0707ad28
status: finished
publishable: true
held_reason: null
lon: -123.075818415
lat: 44.045166215
eave_height_m: 9.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001351
  review: pipeline/manual-review/85001351-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85001351.py
model_file: models/oregon/lane/models-by-gers/8a79b5d4-c954-45db-b8ac-bb4a0707ad28.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.075818415
  lat: 44.045166215
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000014000000e93ea5efdac45ec06f4095e4ca054640956bc0d6dbc45ec003006ce5ca05464060cb2bd7dbc45ec0ce908543ca0546406ba1bf2bddc45ec063505c44ca05464095206d2dddc45ec0cadfbda3c60546405f80d82dddc45ec0ace0b721c60546402ae0432eddc45ec00027ca94c5054640e81ec830ddc45ec06121ce1ec305464060b1868bdcc45ec037a2201dc30546408a50114cdac45ec00d23731bc305464063f7787cd6c45ec0ba241818c305464003d8367bd6c45ec0a17ab5edc505464003d8367bd6c45ec03596b036c6054640b0d9db77d6c45ec0bc53a63dca054640fd70ebc9d7c45ec07b922a40ca054640321180c9d7c45ec0338408ddca054640852348a5d8c45ec05d03b6deca0546407fa88f1bd9c45ec0f2c28cdfca054640cc84baa3dac45ec0da80bee3ca054640e93ea5efdac45ec06f4095e4ca054640
  bbox:
  - -123.0760004
  - 44.0450163
  - -123.0755901
  - 44.0452544
  index_anchor_offset_m: 2.38
---

# 85001351 — Johnson Hall

E. 13th between University and Kincaid Sts., Eugene, Lane County, Oregon.

Status **finished**. GERS `8a79b5d4-c954-45db-b8ac-bb4a0707ad28`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001351.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
