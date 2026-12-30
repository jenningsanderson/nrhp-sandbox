---
nrhp_ref: '12000900'
nrhp_refs_all:
- '12000900'
name: Rose City Golf Clubhouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2200 NE 71st Ave.
gers_id: 6b6270fd-6780-4e46-9aeb-96ac7bcfdefa
status: finished
publishable: true
held_reason: null
lon: -122.58998625652175
lat: 45.53805805217391
eave_height_m: 4.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000900.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000900.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000900
  review: pipeline/manual-review/12000900-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: shingle upper cladding over brick ground floor (embedded
    photos), extra dormers, large chimney retained, azimuth to front gable'
sculpt: sculpt.py
source_script: pipeline/manual/12000900.py
model_file: models/oregon/multnomah/models-by-gers/6b6270fd-6780-4e46-9aeb-96ac7bcfdefa.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.58998625652175
  lat: 45.53805805217391
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000170000004afc40a8c1a55ec0a869bc19dac4464044842458c1a55ec0aef8e17bdac4464098570971c0a55ec04af1f109d9c44640e50ef681bfa55ec0c6de8b2fdac44640923b1169c0a55ec02ae67ba1dbc446409255b6b4bfa55ec012b81a7edcc44640f1e72510c0a55ec0d0aee710ddc446400aa359d9bea55ec05930968edec44640a994e876c0a55ec0a5654925e1c44640b587bd50c0a55ec0334e4354e1c446408b8faa81c1a55ec092da7a3ce3c446403849980ec2a55ec0ceb0ac8fe2c446400dc74ed3c2a55ec0d3533fcae3c44640552ef944c3a55ec0bb59283ee3c446401fb9da2fc4a55ec0329ef7b5e4c44640d6a71c93c5a55ec009f76f03e3c4464077cdf5c7c5a55ec0c18c2958e3c44640d085ec17c7a55ec04b1a48bce1c4464053c66416c6a55ec0d5a76620e0c44640c553347bc5a55ec0ce88d2dee0c446405b649698c2a55ec00c570740dcc446400dc74ed3c2a55ec0a1bab9f8dbc446404afc40a8c1a55ec0a869bc19dac44640
  bbox:
  - -122.5902767
  - 45.5378735
  - -122.5897735
  - 45.5382297
  index_anchor_offset_m: 2.1
---

# 12000900 — Rose City Golf Clubhouse

2200 NE 71st Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6b6270fd-6780-4e46-9aeb-96ac7bcfdefa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000900.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: shingle upper cladding over brick ground floor (embedded photos), extra dormers, large chimney retained, azimuth to front gable
