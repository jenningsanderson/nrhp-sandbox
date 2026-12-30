---
nrhp_ref: '74001712'
nrhp_refs_all:
- '74001712'
name: St. John's Episcopal Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: Foot of SE Spokane St.
gers_id: 12a30ab5-b695-442e-ac96-f048b52086ad
status: finished
publishable: true
held_reason: null
lon: -122.66142132222222
lat: 45.465284588888885
eave_height_m: 4.4
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001712
  review: pipeline/manual-review/74001712-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: vestibule tower/spire moved to front gable end (photo),
    total corrected to spire 12.8m (was 7.4), azimuth to front'
sculpt: sculpt.py
source_script: pipeline/manual/74001712.py
model_file: models/oregon/multnomah/models-by-gers/12a30ab5-b695-442e-ac96-f048b52086ad.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66142132222222
  lat: 45.465284588888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000cff8beb854aa5ec0b77bb94f8ebb464088abb99253aa5ec07cc564bb8cbb4640b832f2c352aa5ec0b71f95078ebb4640992a189554aa5ec0d4a2998290bb4640f85dc76e55aa5ec0f87eb4498fbb46403a083a5a55aa5ec0340d2f2d8fbb4640b654940156aa5ec09301fb438ebb4640d4e3086355aa5ec02fb253628dbb4640cff8beb854aa5ec0b77bb94f8ebb4640
  bbox:
  - -122.6614994
  - 45.4652323
  - -122.6613016
  - 45.4653476
  index_anchor_offset_m: 1.56
---

# 74001712 — St. John's Episcopal Church

Foot of SE Spokane St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `12a30ab5-b695-442e-ac96-f048b52086ad`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001712.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: vestibule tower/spire moved to front gable end (photo), total corrected to spire 12.8m (was 7.4), azimuth to front
