---
nrhp_ref: '98001121'
nrhp_refs_all:
- '98001121'
name: Povey, John E. G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1312 NE Tillamock St.
gers_id: 0b877c17-db6d-4777-bcd2-0ac57567450d
status: finished
publishable: true
held_reason: null
lon: -122.65211733846155
lat: 45.53728542307692
eave_height_m: 6.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001121
  review: pipeline/manual-review/98001121-REVIEW.md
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
source_script: pipeline/manual/98001121.py
model_file: models/oregon/multnomah/models-by-gers/0b877c17-db6d-4777-bcd2-0ac57567450d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65211733846155
  lat: 45.53728542307692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000076eff2bebba95ec0cf543ebac7c44640647ec921bda95ec0295888b3c7c44640709fb01fbda95ec0e24f9ec3c6c44640e773ee76bda95ec0b8d0f0c1c6c44640e157f66ebda95ec0ae484c50c3c446408e171c6fbca95ec096067e54c3c4464023d7f26fbca95ec0a2c8a4d0c3c4464064b213b9bba95ec0f5c6ffd3c3c44640b8b06ebcbba95ec00cd58338c5c44640b86b5386bba95ec0a1945a39c5c44640d6c9198abba95ec01d0c2bcbc6c44640b8b06ebcbba95ec0884c54cac6c4464076eff2bebba95ec0cf543ebac7c44640
  bbox:
  - -122.652189
  - 45.5372105
  - -122.6520706
  - 45.5373452
  index_anchor_offset_m: 1.23
---

# 98001121 — Povey, John E. G., House

1312 NE Tillamock St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0b877c17-db6d-4777-bcd2-0ac57567450d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
