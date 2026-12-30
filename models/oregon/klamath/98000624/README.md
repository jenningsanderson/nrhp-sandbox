---
nrhp_ref: '98000624'
nrhp_refs_all:
- '98000624'
name: Goeller, Fred, House
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 234 Riverside Dr.
gers_id: a9de8276-07c0-4d43-8071-b90c8250a39c
status: finished
publishable: true
held_reason: null
lon: -121.79137094117647
lat: 42.217488058823534
eave_height_m: 7.0
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000624.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000624.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000624
  review: pipeline/manual-review/98000624-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98000624.py
model_file: models/oregon/klamath/models-by-gers/a9de8276-07c0-4d43-8071-b90c8250a39c.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.79137094117647
  lat: 42.217488058823534
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001100000034bdc458a6725ec07520eba9d51b4540ab07cc43a6725ec076887fd8d21b4540a67ede54a4725ec0b8770dfad21b45405fb87361a4725ec03a22dfa5d41b45405e9ece15a5725ec06aa67b9dd41b454017d86322a5725ec0bcccb051d61b4540d04543c6a3725ec05dc47762d61b4540a0c1a6cea3725ec0cd0358e4d71b45409413ed2aa4725ec0fd87f4dbd71b45404d4d8237a4725ec073840ce4d91b454010cd3cb9a6725ec061191bbad91b45404051d9b0a6725ec0388600e0d81b4540f870c971a7725ec0670a9dd7d81b454027f56569a7725ec01ba19fa9d71b45404bb1a371a8725ec07aa9d898d71b454092770e65a8725ec004adc090d51b454034bdc458a6725ec07520eba9d51b4540
  bbox:
  - -121.791531
  - 42.217372
  - -121.791246
  - 42.217587
  index_anchor_offset_m: 3.24
---

# 98000624 — Goeller, Fred, House

234 Riverside Dr., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `a9de8276-07c0-4d43-8071-b90c8250a39c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000624.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
