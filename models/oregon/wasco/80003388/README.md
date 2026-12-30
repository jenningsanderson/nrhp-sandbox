---
nrhp_ref: '80003388'
nrhp_refs_all:
- '80003388'
name: Moody, Malcolm A., House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 300 W. 13th St.
gers_id: b2c8f278-8d02-495b-ba75-c6dcde2e6dc8
status: finished
publishable: true
held_reason: null
lon: -121.1936293
lat: 45.59645342
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003388
  review: pipeline/manual-review/80003388-REVIEW.md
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
source_script: pipeline/manual/80003388.py
model_file: models/oregon/wasco/models-by-gers/b2c8f278-8d02-495b-ba75-c6dcde2e6dc8.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.1936293
  lat: 45.59645342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007345ce67654c5ec09d7c1fb358cc4640eb950dc6634c5ec0159f4ced56cc464068ffa8f2624c5ec00861246a58cc4640f0ae6994644c5ec0903ef72f5acc46407345ce67654c5ec09d7c1fb358cc4640
  bbox:
  - -121.1936893
  - 45.5964028
  - -121.1935393
  - 45.5965023
  index_anchor_offset_m: 1.17
---

# 80003388 — Moody, Malcolm A., House

300 W. 13th St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `b2c8f278-8d02-495b-ba75-c6dcde2e6dc8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003388.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
