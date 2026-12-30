---
nrhp_ref: '06001032'
nrhp_refs_all:
- '06001032'
name: Thompson--Roach Building
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 544-550 E. 13th Ave.
gers_id: 08099f01-a9a8-487a-9045-0d1eaff43e7b
status: finished
publishable: true
held_reason: null
lon: -123.08447132857142
lat: 44.0453056
eave_height_m: 4.9
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001032
  review: pipeline/manual-review/06001032-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/06001032.py
model_file: models/oregon/lane/models-by-gers/08099f01-a9a8-487a-9045-0d1eaff43e7b.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08447132857142
  lat: 44.0453056
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000ef1b5f7b66c55ec0b336d77ad0054640ac90f2936ac55ec0b93bc670d0054640b295e1896ac55ec0aa44d95bca054640c5234cac67c55ec0ec055559ca0546405ae322ad67c55ec0d5f7d0f4c80546401984036b66c55ec04038faf3c8054640ef1b5f7b66c55ec0b336d77ad0054640
  bbox:
  - -123.08463
  - 44.0451951
  - -123.0843761
  - 44.0454248
  index_anchor_offset_m: 3.8
---

# 06001032 — Thompson--Roach Building

544-550 E. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `08099f01-a9a8-487a-9045-0d1eaff43e7b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001032.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
