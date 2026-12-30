---
nrhp_ref: '88000087'
nrhp_refs_all:
- '88000087'
name: New Taggart Hotel
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 215 NW Greenwood Ave.
gers_id: e621d9b4-d1a2-40cb-813a-076024d725f9
status: finished
publishable: true
held_reason: null
lon: -121.31077035999999
lat: 44.05975758
eave_height_m: 7.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000087
  review: pipeline/manual-review/88000087-REVIEW.md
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
source_script: pipeline/manual/88000087.py
model_file: models/oregon/deschutes/models-by-gers/e621d9b4-d1a2-40cb-813a-076024d725f9.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31077035999999
  lat: 44.05975758
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000bd06d8a2e0535ec045acb47ba807464067c8c221e5535ec0eb7a585ea80746406cadd458e7535ec023ced435a4074640de718a8ee4535ec0cbd6fa22a1074640bd06d8a2e0535ec045acb47ba8074640
  bbox:
  - -121.3109953
  - 44.059605
  - -121.3105857
  - 44.0598292
  index_anchor_offset_m: 1.84
---

# 88000087 — New Taggart Hotel

215 NW Greenwood Ave., Bend, Deschutes County, Oregon.

Status **finished**. GERS `e621d9b4-d1a2-40cb-813a-076024d725f9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
