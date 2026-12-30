---
nrhp_ref: '98000209'
nrhp_refs_all:
- '98000209'
name: United Presbyterian Church of Shedd
state: oregon
county: Linn
county_slug: linn
city: Shedd
address: 30045 OR 99 E
gers_id: 74431d78-a9b0-4951-b0d3-6a2cef61a52e
status: finished
publishable: true
held_reason: null
lon: -123.11001759999999
lat: 44.4604784
eave_height_m: 4.8
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000209
  review: pipeline/manual-review/98000209-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: steeple total corrected to Sec7 45ft=13.7m (13.8 modelled;
    was 8.6), NW tower retained, azimuth to west front'
sculpt: sculpt.py
source_script: pipeline/manual/98000209.py
model_file: models/oregon/linn/models-by-gers/74431d78-a9b0-4951-b0d3-6a2cef61a52e.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.11001759999999
  lat: 44.4604784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007e8cb96b09c75ec0967a1684f23a4640c4ea8f300cc75ec0967a1684f23a4640c4ea8f300cc75ec0bbecd79dee3a46407e8cb96b09c75ec0bbecd79dee3a46407e8cb96b09c75ec0967a1684f23a4640
  bbox:
  - -123.110119
  - 44.460407
  - -123.10995
  - 44.460526
  index_anchor_offset_m: 1.88
---

# 98000209 — United Presbyterian Church of Shedd

30045 OR 99 E, Shedd, Linn County, Oregon.

Status **finished**. GERS `74431d78-a9b0-4951-b0d3-6a2cef61a52e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000209.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: steeple total corrected to Sec7 45ft=13.7m (13.8 modelled; was 8.6), NW tower retained, azimuth to west front
