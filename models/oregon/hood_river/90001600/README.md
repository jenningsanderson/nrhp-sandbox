---
nrhp_ref: '90001600'
nrhp_refs_all:
- '90001600'
name: Murphy, Lester and Hazel, House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1006 Sherman St.
gers_id: a4104f25-382f-4878-a2d0-319d5bebda53
status: finished
publishable: true
held_reason: null
lon: -121.5217638
lat: 45.7073448
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001600.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001600.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001600
  review: pipeline/manual-review/90001600-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001600.py
model_file: models/oregon/hood_river/models-by-gers/a4104f25-382f-4878-a2d0-319d5bebda53.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5217638
  lat: 45.7073448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d8f335cb65615ec077f4bf5c8bda46400778d2c265615ec049d8b79388da46400fb743c362615ec0eacf7ea488da4640f77475c762615ec018ec866d8bda4640d8f335cb65615ec077f4bf5c8bda4640
  bbox:
  - -121.521838
  - 45.707293
  - -121.521653
  - 45.70738
  index_anchor_offset_m: 1.71
---

# 90001600 — Murphy, Lester and Hazel, House

1006 Sherman St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `a4104f25-382f-4878-a2d0-319d5bebda53`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001600.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
