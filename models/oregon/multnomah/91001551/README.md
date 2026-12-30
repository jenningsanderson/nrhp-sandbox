---
nrhp_ref: '91001551'
nrhp_refs_all:
- '91001551'
name: Haseltine, William A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3231 NE. U. S. Grant Pl.
gers_id: d2004ee6-3c29-4d4a-b546-72a5a1567b62
status: finished
publishable: true
held_reason: null
lon: -122.63220785
lat: 45.53804415
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001551.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001551.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001551
  review: pipeline/manual-review/91001551-REVIEW.md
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
source_script: pipeline/manual/91001551.py
model_file: models/oregon/multnomah/models-by-gers/d2004ee6-3c29-4d4a-b546-72a5a1567b62.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63220785
  lat: 45.53804415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000348e475f77a85ec0b3ddf3b2dcc44640118dee2076a85ec0895e46b1dcc446401e2ad72574a85ec03660ebaddcc44640366ca52174a85ec03981446ee1c44640f32e281d76a85ec08d7f9f71e1c44640524e6a1e76a85ec0ab9e82b2dfc44640764fc35c77a85ec0d51d30b4dfc44640348e475f77a85ec0b3ddf3b2dcc44640
  bbox:
  - -122.6322859
  - 45.5379846
  - -122.6320881
  - 45.53813
  index_anchor_offset_m: 2.18
---

# 91001551 — Haseltine, William A., House

3231 NE. U. S. Grant Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d2004ee6-3c29-4d4a-b546-72a5a1567b62`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001551.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
