---
nrhp_ref: '80003386'
nrhp_refs_all:
- '80003386'
name: Townley, W. J., House
state: oregon
county: Union
county_slug: union
city: Union
address: 782 N. 5th St.
gers_id: 2b124339-232e-4091-b59d-90250698a3ae
status: finished
publishable: true
held_reason: null
lon: -117.8716177
lat: 45.2141123
eave_height_m: 7.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003386.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003386.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003386
  review: pipeline/manual-review/80003386-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003386.py
model_file: models/oregon/union/models-by-gers/2b124339-232e-4091-b59d-90250698a3ae.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -117.8716177
  lat: 45.2141123
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005f57dd34c7775dc0236b685e699b46409e961fb8ca775dc0fabda838699b464069df81a6ca775dc01f16c506669b4640f3ffaa23c7775dc049c3842c669b46405f57dd34c7775dc0236b685e699b4640
  bbox:
  - -117.871748
  - 45.2140511
  - -117.8715295
  - 45.2141531
  index_anchor_offset_m: 2.0
---

# 80003386 — Townley, W. J., House

782 N. 5th St., Union, Union County, Oregon.

Status **finished**. GERS `2b124339-232e-4091-b59d-90250698a3ae`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003386.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
