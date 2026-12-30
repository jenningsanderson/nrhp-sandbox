---
nrhp_ref: '00001017'
nrhp_refs_all:
- '00001017'
name: First Regiment Armory Annex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 123 NW Eleventh Ave.
gers_id: 9f8a39a9-5c74-469e-885b-01e0e5a47ea6
status: finished
publishable: true
held_reason: null
lon: -122.68159276000002
lat: 45.52420946
eave_height_m: 11
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001017
  review: pipeline/manual-review/00001017-REVIEW.md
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
source_script: pipeline/manual/00001017.py
model_file: models/oregon/multnomah/models-by-gers/9f8a39a9-5c74-469e-885b-01e0e5a47ea6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68159276000002
  lat: 45.52420946
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004c8688409aab5ec0861f9c4f1dc346409f9e2dd6a6ab5ec0b61902db1cc3464004954ca9a6ab5ec0bbe12d4613c34640b17ca7139aab5ec0f627f1b913c346404c8688409aab5ec0861f9c4f1dc34640
  bbox:
  - -122.6820579
  - 45.5240257
  - -122.6812791
  - 45.524332
  index_anchor_offset_m: 6.81
---

# 00001017 — First Regiment Armory Annex

123 NW Eleventh Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9f8a39a9-5c74-469e-885b-01e0e5a47ea6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001017.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
