---
nrhp_ref: '01001402'
nrhp_refs_all:
- '01001402'
name: Psi Alpha Chapter, Chi Omega House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1461 Alder St.
gers_id: 456d4b10-f6a4-40c7-a3f4-4fcbba404426
status: finished
publishable: true
held_reason: null
lon: -123.08181298571428
lat: 44.043561000000004
eave_height_m: 9.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001402.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001402.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001402
  review: pipeline/manual-review/01001402-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: Tudor-arch entry and 2-storey bay narrowed to photo scale
    (oversize glass panel reduced), azimuth to west front, total to chimney'
sculpt: sculpt.py
source_script: pipeline/manual/01001402.py
model_file: models/oregon/lane/models-by-gers/456d4b10-f6a4-40c7-a3f4-4fcbba404426.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08181298571428
  lat: 44.043561000000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f327e08d3bc55ec0726e13ee95054640cea1b19b3ec55ec0603134e895054640f20467953ec55ec04c21eb048f054640dce511923bc55ec0c99ef3098f0546405f68098d3bc55ec0328bf5b292054640ff48c78b3bc55ec0e3fbe25295054640f327e08d3bc55ec0726e13ee95054640
  bbox:
  - -123.0819463
  - 44.0434271
  - -123.0817594
  - 44.043638
  index_anchor_offset_m: 9.13
---

# 01001402 — Psi Alpha Chapter, Chi Omega House

1461 Alder St., Eugene, Lane County, Oregon.

Status **finished**. GERS `456d4b10-f6a4-40c7-a3f4-4fcbba404426`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01001402.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: Tudor-arch entry and 2-storey bay narrowed to photo scale (oversize glass panel reduced), azimuth to west front, total to chimney
