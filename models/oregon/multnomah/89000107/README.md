---
nrhp_ref: '89000107'
nrhp_refs_all:
- '89000107'
name: Raabe, Capt. George, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1506--08 SE Taylor
gers_id: d1caeff0-1dd5-4fa4-b028-dc41d92390d7
status: finished
publishable: true
held_reason: null
lon: -122.6501944
lat: 45.514869499999996
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000107
  review: pipeline/manual-review/89000107-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: eave/total lowered to 1.5-storey bellcast form in photo
    (was 9.7m ridge), half-tower/dormer rescaled, azimuth to north front'
sculpt: sculpt.py
source_script: pipeline/manual/89000107.py
model_file: models/oregon/multnomah/models-by-gers/d1caeff0-1dd5-4fa4-b028-dc41d92390d7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6501944
  lat: 45.514869499999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d4916d2a9ca95ec0b4be92f5e5c146401553e9279ca95ec0b8e52329e9c14640092ccab69da95ec07724a82be9c14640c76a4eb99da95ec073fd16f8e5c14640d4916d2a9ca95ec0b4be92f5e5c14640
  bbox:
  - -122.6502517
  - 45.5148303
  - -122.650156
  - 45.5149283
  index_anchor_offset_m: 1.31
---

# 89000107 — Raabe, Capt. George, House

1506--08 SE Taylor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `d1caeff0-1dd5-4fa4-b028-dc41d92390d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000107.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: eave/total lowered to 1.5-storey bellcast form in photo (was 9.7m ridge), half-tower/dormer rescaled, azimuth to north front
