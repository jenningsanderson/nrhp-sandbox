---
nrhp_ref: '84002954'
nrhp_refs_all:
- '84002954'
name: Clatsop County Courthouse
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 749 Commerical St.
gers_id: 52b9eff4-c7bf-4014-9412-5148630d6212
status: finished
publishable: true
held_reason: null
lon: -123.83250674000001
lat: 46.18810604
eave_height_m: 16.5
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002954.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002954.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002954
  review: pipeline/manual-review/84002954-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84002954.py
model_file: models/oregon/clatsop/models-by-gers/52b9eff4-c7bf-4014-9412-5148630d6212.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.83250674000001
  lat: 46.18810604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f2ae1f074af55ec0f24817f60f1847402a64f89944f55ec063601dc70f1847403657cd7344f55ec0ffebdcb4191847409966bad749f55ec0f91400e319184740f2ae1f074af55ec0f24817f60f184740
  bbox:
  - -123.8326433
  - 46.1879815
  - -123.832303
  - 46.18829
  index_anchor_offset_m: 4.21
---

# 84002954 — Clatsop County Courthouse

749 Commerical St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `52b9eff4-c7bf-4014-9412-5148630d6212`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002954.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
