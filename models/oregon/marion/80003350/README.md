---
nrhp_ref: '80003350'
nrhp_refs_all:
- '80003350'
name: Gilbert, Andrew T., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 116 Marion St., NE
gers_id: c2e36edd-d6c0-47dd-8cb7-f65fdc295af7
status: finished
publishable: true
held_reason: null
lon: -123.04106856842104
lat: 44.94524669473684
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003350.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003350.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003350
  review: pipeline/manual-review/80003350-REVIEW.md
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
source_script: pipeline/manual/80003350.py
model_file: models/oregon/marion/models-by-gers/c2e36edd-d6c0-47dd-8cb7-f65fdc295af7.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04106856842104
  lat: 44.94524669473684
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000130000003ddd2f559fc25ec0a7446d76ff7846404e14d7e7a0c25ec0be9aa84a0079464013e2804ca1c25ec0c49f974000794640fbe4cd86a1c25ec0dcb35318007946407e95d7a5a1c25ec0bfe25fbaff784640d1c144cda1c25ec0e9a9c42bff7846407e39b35da1c25ec0b9c903ecfe784640e3b9089da1c25ec0e90b21e7fd7846400146e1c4a1c25ec031009efefd784640b97f76d1a1c25ec0ba5972cbfd7846406c104130a2c25ec0d8d47954fc78464018b6c1e4a1c25ec0e4b0451cfc784640cb2f8331a2c25ec04a4edce0fa7846407e840607a0c25ec00318e0ccf978464002abd9b99fc25ec05c8bbbe6fa78464025e07c8f9fc25ec038f7578ffb7846401af043ef9ec25ec0433d7d04fe7846403d224b8b9fc25ec02552e45afe7846403ddd2f559fc25ec0a7446d76ff784640
  bbox:
  - -123.0411495
  - 44.9451233
  - -123.0409506
  - 44.9453214
  index_anchor_offset_m: 2.95
---

# 80003350 — Gilbert, Andrew T., House

116 Marion St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `c2e36edd-d6c0-47dd-8cb7-f65fdc295af7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003350.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
