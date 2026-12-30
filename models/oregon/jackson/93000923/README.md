---
nrhp_ref: '93000923'
nrhp_refs_all:
- '93000923'
name: Patton, Hamilton and Edith, House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 245 Valley View Dr.
gers_id: fd993b63-c8d7-417a-adb1-47d86a54ab5c
status: finished
publishable: true
held_reason: null
lon: -122.84308148571428
lat: 42.332486
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000923
  review: pipeline/manual-review/93000923-REVIEW.md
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
source_script: pipeline/manual/93000923.py
model_file: models/oregon/jackson/models-by-gers/fd993b63-c8d7-417a-adb1-47d86a54ab5c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.84308148571428
  lat: 42.332486
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000896a0025f4b55ec0b77bb94f8e2a4540bf219e36f4b55ec02c58f498922a4540ed855d6ff6b55ec03862d284922a45401df3f054f6b55ec059935d1f8c2a45409abb4c03f5b55ec07d0d1c2b8c2a454035971b0cf5b55ec0e7ff55478e2a4540896a0025f4b55ec0b77bb94f8e2a4540
  bbox:
  - -122.8431662
  - 42.3324012
  - -122.8430264
  - 42.3325988
  index_anchor_offset_m: 5.25
---

# 93000923 — Patton, Hamilton and Edith, House

245 Valley View Dr., Medford, Jackson County, Oregon.

Status **finished**. GERS `fd993b63-c8d7-417a-adb1-47d86a54ab5c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000923.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
