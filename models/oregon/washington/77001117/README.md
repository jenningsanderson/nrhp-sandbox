---
nrhp_ref: '77001117'
nrhp_refs_all:
- '77001117'
name: Imbrie Farm
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: NE of Hillsboro off U.S. 26
gers_id: 81fd5d7e-70fd-448b-b844-65f3fa3209c4
status: finished
publishable: true
held_reason: null
lon: -122.90051529230769
lat: 45.54904121538462
eave_height_m: 7.2
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001117
  review: pipeline/manual-review/77001117-REVIEW.md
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
source_script: pipeline/manual/77001117.py
model_file: models/oregon/washington/models-by-gers/81fd5d7e-70fd-448b-b844-65f3fa3209c4.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.90051529230769
  lat: 45.54904121538462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000036453646a1b95ec05ad18b7f44c64640b9c72d41a1b95ec0a191beff45c6464025ac32f8a0b95ec0a191beff45c6464025ac32f8a0b95ec0c319b27048c646401fec5e38a1b95ec0c319b27048c646406ccec133a1b95ec0ec3603b749c64640b3d30feaa2b95ec010b1c1c249c64640305118efa2b95ec0c319b27048c646405943f34aa3b95ec0c319b27048c646405943f34aa3b95ec0a191beff45c6464000cd7bf7a2b95ec0a191beff45c6464047aaeffca2b95ec07e4b4a8b44c6464036453646a1b95ec05ad18b7f44c64640
  bbox:
  - -122.9005916
  - 45.5489654
  - -122.9004498
  - 45.549126
  index_anchor_offset_m: 0.91
---

# 77001117 — Imbrie Farm

NE of Hillsboro off U.S. 26, Hillsboro, Washington County, Oregon.

Status **finished**. GERS `81fd5d7e-70fd-448b-b844-65f3fa3209c4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001117.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
