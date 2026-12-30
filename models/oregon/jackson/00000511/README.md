---
nrhp_ref: '00000511'
nrhp_refs_all:
- '00000511'
name: Mt. Stella Lookout
state: oregon
county: Jackson
county_slug: jackson
city: Prospect
address: Approx. 2.5 mi. N of Union Cr.
gers_id: 2188c5e4-21c5-4dac-8c7b-5e324bd59179
status: finished
publishable: true
held_reason: null
lon: -122.43470402
lat: 42.93757984
eave_height_m: 11.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000511.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000511.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000511
  review: pipeline/manual-review/00000511-REVIEW.md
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
source_script: pipeline/manual/00000511.py
model_file: models/oregon/jackson/models-by-gers/2188c5e4-21c5-4dac-8c7b-5e324bd59179.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.43470402
  lat: 42.93757984
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002a368bbcd19b5ec06f95cc560378454088c55eded29b5ec0229c604903784540e1dfb1e9d29b5ec0827cbf8701784540fa9ae5b2d19b5ec064350296017845402a368bbcd19b5ec06f95cc5603784540
  bbox:
  - -122.4347481
  - 42.9375467
  - -122.434674
  - 42.9376019
  index_anchor_offset_m: 0.83
---

# 00000511 — Mt. Stella Lookout

Approx. 2.5 mi. N of Union Cr., Prospect, Jackson County, Oregon.

Status **finished**. GERS `2188c5e4-21c5-4dac-8c7b-5e324bd59179`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000511.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
