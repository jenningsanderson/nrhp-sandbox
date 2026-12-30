---
nrhp_ref: '11000977'
nrhp_refs_all:
- '11000977'
name: Winn Barn
state: oregon
county: Umatilla
county_slug: umatilla
city: Weston
address: 79560 Winn Rd.
gers_id: a49eacfc-38c3-4c8d-bb91-740402535eec
status: finished
publishable: true
held_reason: null
lon: -118.40608965555556
lat: 45.84090388888889
eave_height_m: 4.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000977
  review: pipeline/manual-review/11000977-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/11000977.py
model_file: models/oregon/umatilla/models-by-gers/a49eacfc-38c3-4c8d-bb91-740402535eec.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.40608965555556
  lat: 45.84090388888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000f5b63e51fe995dc0771a1f1ca2eb464067bad749fd995dc0ada3aa09a2eb46405bb0f95dfd995dc01904b1c79feb464026e88aadfb995dc0c0d254aa9feb4640f002db77fb995dc02ed27aaea5eb4640259a9bcafd995dc016bebed6a5eb464084d0e6ddfd995dc0710ff8b2a3eb464013fefb42fe995dc0170caeb9a3eb4640f5b63e51fe995dc0771a1f1ca2eb4640
  bbox:
  - -118.4061473
  - 45.8408101
  - -118.4059734
  - 45.8409985
  index_anchor_offset_m: 2.18
---

# 11000977 — Winn Barn

79560 Winn Rd., Weston, Umatilla County, Oregon.

Status **finished**. GERS `a49eacfc-38c3-4c8d-bb91-740402535eec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000977.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
