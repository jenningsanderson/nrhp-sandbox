---
nrhp_ref: '79002062'
nrhp_refs_all:
- '79002062'
name: Oak Grove Schoolhouse
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: SW of Hood River at 2121 Reed Rd.
gers_id: 1c726033-26cb-44aa-9226-38b7222d39f3
status: finished
publishable: true
held_reason: null
lon: -121.5864624
lat: 45.660728999999996
eave_height_m: 7.6
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002062
  review: pipeline/manual-review/79002062-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: bell-tower cupola raised to Sec7 50ft (15.2m total; cornice
    25ft eave retained), spurious chimney removed, cornice band added, azimuth to front'
sculpt: sculpt.py
source_script: pipeline/manual/79002062.py
model_file: models/oregon/hood_river/models-by-gers/1c726033-26cb-44aa-9226-38b7222d39f3.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5864624
  lat: 45.660728999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a33d5e4887655ec0fe277ff78ed4464050e3defc86655ec05307793d98d44640ef586c938a655ec0056a317898d4464042b3ebde8a655ec0b18a37328fd44640a33d5e4887655ec0fe277ff78ed44640
  bbox:
  - -121.586601
  - 45.660613
  - -121.586364
  - 45.660903
  index_anchor_offset_m: 3.57
---

# 79002062 — Oak Grove Schoolhouse

SW of Hood River at 2121 Reed Rd., Hood River, Hood River County, Oregon.

Status **finished**. GERS `1c726033-26cb-44aa-9226-38b7222d39f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002062.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: bell-tower cupola raised to Sec7 50ft (15.2m total; cornice 25ft eave retained), spurious chimney removed, cornice band added, azimuth to front
