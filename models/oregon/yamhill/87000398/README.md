---
nrhp_ref: '87000398'
nrhp_refs_all:
- '87000398'
name: Morse House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 409 Oak St.
gers_id: e4119952-6e46-45b1-9b04-fb4edd4d4754
status: finished
publishable: true
held_reason: null
lon: -123.08008757142856
lat: 45.22211928571429
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000398
  review: pipeline/manual-review/87000398-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000398.py
model_file: models/oregon/yamhill/models-by-gers/e4119952-6e46-45b1-9b04-fb4edd4d4754.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08008757142856
  lat: 45.22211928571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f5108dee20c55ec057b439ce6d9c4640a2d0b2ee1fc55ec0e1b721c66b9c4640c7f484251ec55ec0d4d51d8b6d9c4640734c16f71fc55ec02b85402e719c4640960854ff20c55ec0f086342a709c46403df19c2d20c55ec00fd4298f6e9c4640f5108dee20c55ec057b439ce6d9c4640
  bbox:
  - -123.080139
  - 45.222039
  - -123.079965
  - 45.222204
  index_anchor_offset_m: 3.17
---

# 87000398 — Morse House

409 Oak St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `e4119952-6e46-45b1-9b04-fb4edd4d4754`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000398.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
