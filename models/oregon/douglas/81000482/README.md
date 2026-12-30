---
nrhp_ref: '81000482'
nrhp_refs_all:
- '81000482'
name: Rice, Napoleon, House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 709 Kane St.
gers_id: f9b28743-124d-4455-804c-916b309d39ec
status: finished
publishable: true
held_reason: null
lon: -123.34302036
lat: 43.20636424
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000482
  review: pipeline/manual-review/81000482-REVIEW.md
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
source_script: pipeline/manual/81000482.py
model_file: models/oregon/douglas/models-by-gers/f9b28743-124d-4455-804c-916b309d39ec.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34302036
  lat: 43.20636424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007d7ac784f3d55ec0778368ad689a454036b7f8caf2d55ec0db9ec5f76a9a4540355200d6f4d55ec0752f41576c9a45407c15cf8ff5d55ec0a6d3ba0d6a9a45407d7ac784f3d55ec0778368ad689a4540
  bbox:
  - -123.3431129
  - 43.2063195
  - -123.3429439
  - 43.2064313
  index_anchor_offset_m: 1.4
---

# 81000482 — Rice, Napoleon, House

709 Kane St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `f9b28743-124d-4455-804c-916b309d39ec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000482.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
