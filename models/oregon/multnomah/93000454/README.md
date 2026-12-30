---
nrhp_ref: '93000454'
nrhp_refs_all:
- '93000454'
name: Freiwald, Gustav, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1810 NE. Fifteenth Ave.
gers_id: 1b3b718d-ce3f-4d55-b2e2-5e1564ad354f
status: finished
publishable: true
held_reason: null
lon: -122.65015717692307
lat: 45.53595984615385
eave_height_m: 7.2
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000454.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000454.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000454
  review: pipeline/manual-review/93000454-REVIEW.md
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
source_script: pipeline/manual/93000454.py
model_file: models/oregon/multnomah/models-by-gers/1b3b718d-ce3f-4d55-b2e2-5e1564ad354f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65015717692307
  lat: 45.53595984615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000008c248b459da95ec06ee0698d9cc44640560b91789ea95ec015dd1f949cc4464038c4d3869ea95ec0d070146a97c44640eb747ba49ca95ec041b62c5f97c4464057b5a4a39ca95ec0bebd6bd097c44640693dd7529ba95ec018c1b5c997c44640d47d00529ba95ec053d9661998c44640b14e95ef99a95ec0171dda1198c44640583442e499a95ec0c282a0489cc44640a55824dc9aa95ec03f00a94d9cc446404639e2da9aa95ec0150b32b89cc44640f764b4449da95ec062049ec59cc446408c248b459da95ec06ee0698d9cc44640
  bbox:
  - -122.6503007
  - 45.5358695
  - -122.6500178
  - 45.5360343
  index_anchor_offset_m: 0.5
---

# 93000454 — Freiwald, Gustav, House

1810 NE. Fifteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1b3b718d-ce3f-4d55-b2e2-5e1564ad354f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000454.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
