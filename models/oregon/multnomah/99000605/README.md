---
nrhp_ref: '99000605'
nrhp_refs_all:
- '99000605'
name: Holden, William B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6347 SE Yamhill
gers_id: 8430ea6d-96f7-4547-9dc4-bab00aa8f271
status: finished
publishable: true
held_reason: null
lon: -122.59928618666666
lat: 45.5149293
eave_height_m: 5.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000605
  review: pipeline/manual-review/99000605-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/99000605.py
model_file: models/oregon/multnomah/models-by-gers/8430ea6d-96f7-4547-9dc4-bab00aa8f271.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59928618666666
  lat: 45.5149293
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000009c1ac3f759a65ec0d526a9a7eac14640d8bf46ed59a65ec00fa9b3a4edc14640effbdc755ba65ec009a4c4aeedc14640e9f6ed7f5ba65ec0cf21bab1eac14640845cf3f45ba65ec0a6a20cb0eac146409bb5ca025ca65ec06607a6e4e6c1464030478fdf5ba65ec0e9899ddfe6c14640a1a3b0e65ba65ec09649c3dfe5c14640961238c85aa65ec06dca15dee5c14640c696d4bf5aa65ec04e97c5c4e6c146409774948359a65ec013db38bde6c146409d79837959a65ec0ca22032fe9c146407356fabf59a65ec089618731e9c14640eab70abd59a65ec0ed6877a3eac146409c1ac3f759a65ec0d526a9a7eac14640
  bbox:
  - -122.5993659
  - 45.5148275
  - -122.5992111
  - 45.515066
  index_anchor_offset_m: 2.51
---

# 99000605 — Holden, William B., House

6347 SE Yamhill, Portland, Multnomah County, Oregon.

Status **finished**. GERS `8430ea6d-96f7-4547-9dc4-bab00aa8f271`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000605.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
