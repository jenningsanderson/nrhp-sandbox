---
nrhp_ref: '88001037'
nrhp_refs_all:
- '88001037'
name: Williams, C. S., House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1973 Garden Ave.
gers_id: 1808dee8-3c8d-40cb-895d-3d2e63ed18ca
status: finished
publishable: true
held_reason: null
lon: -123.0628523857143
lat: 44.04659554285714
eave_height_m: 3.7
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001037.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001037.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001037
  review: pipeline/manual-review/88001037-REVIEW.md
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
source_script: pipeline/manual/88001037.py
model_file: models/oregon/lane/models-by-gers/1808dee8-3c8d-40cb-895d-3d2e63ed18ca.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0628523857143
  lat: 44.04659554285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002d16d05504c45ec0878ca262f705464062516c6006c45ec0a4fb3905f9054640a3f8421207c45ec09fa05e3af7054640329fbd4406c45ec0acf2f395f6054640bbb0daa106c45ec03b6b5ca4f5054640c22e2f6505c45ec0a76906a7f40546402d16d05504c45ec0878ca262f7054640
  bbox:
  - -123.0629316
  - 44.0465287
  - -123.0627646
  - 44.046662
  index_anchor_offset_m: 0.9
---

# 88001037 — Williams, C. S., House

1973 Garden Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `1808dee8-3c8d-40cb-895d-3d2e63ed18ca`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001037.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
