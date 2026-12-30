---
nrhp_ref: '05001150'
nrhp_refs_all:
- '05001150'
name: Pipes Family House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3045 N. E. 9th Ave.
gers_id: 05e3d5c2-41a2-4b7a-aabc-b45e5824aa70
status: finished
publishable: true
held_reason: null
lon: -122.65693684117647
lat: 45.54495397058823
eave_height_m: 7.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001150
  review: pipeline/manual-review/05001150-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05001150.py
model_file: models/oregon/multnomah/models-by-gers/05e3d5c2-41a2-4b7a-aabc-b45e5824aa70.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65693684117647
  lat: 45.54495397058823
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000004dba2d910baa5ec033ddeba4bec546401ec6ff780aaa5ec0f21b70a7bec5464012a5187b0aaa5ec0d92f8e80c0c5464060fd440a0aaa5ec06eef6481c0c546402a5db00a0aaa5ec068469ad3c0c54640d2730b5d09aa5ec091c547d5c0c5464019517f6209aa5ec05f01f15fc5c54640e8058eba0caa5ec024456458c5c54640940733b70caa5ec049f9a46ec2c54640476d872b0caa5ec0deb87b6fc2c54640e84d452a0caa5ec0c7061c53c1c5464095aeaaa80baa5ec05cc6f253c1c54640ca4e3fa80baa5ec03ef5fef5c0c546406b7418dd0baa5ec0a93528f5c0c5464041f56adb0baa5ec0d4e81f8ebfc54640e27904920baa5ec0d4e81f8ebfc546404dba2d910baa5ec033ddeba4bec54640
  bbox:
  - -122.6570269
  - 45.5448805
  - -122.6568215
  - 45.5450859
  index_anchor_offset_m: 3.62
---

# 05001150 — Pipes Family House

3045 N. E. 9th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `05e3d5c2-41a2-4b7a-aabc-b45e5824aa70`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001150.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
