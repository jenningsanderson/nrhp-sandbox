---
nrhp_ref: '100005017'
nrhp_refs_all:
- '100005017'
name: Miller, Elmer and Linnie, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 89 NE Thompson St.
gers_id: 549c3934-ad99-4377-a1e9-c5f603c48531
status: finished
publishable: true
held_reason: null
lon: -122.66435218571428
lat: 45.539174714285714
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005017
  review: pipeline/manual-review/100005017-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100005017.py
model_file: models/oregon/multnomah/models-by-gers/549c3934-ad99-4377-a1e9-c5f603c48531.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66435218571428
  lat: 45.539174714285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000045fc790984aa5ec034c5d27602c54640f2fd1e0684aa5ec0562de92807c546403e6480fa85aa5ec0146c6d2b07c546405cc246fe85aa5ec0f97e0f0302c546403377e39384aa5ec03b408b0002c546406917789384aa5ec0c984a97702c5464045fc790984aa5ec034c5d27602c54640
  bbox:
  - -122.6644283
  - 45.5391236
  - -122.6643081
  - 45.5392813
  index_anchor_offset_m: 4.03
---

# 100005017 — Miller, Elmer and Linnie, House

89 NE Thompson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `549c3934-ad99-4377-a1e9-c5f603c48531`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005017.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
