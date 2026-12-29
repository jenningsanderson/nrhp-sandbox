---
nrhp_ref: '100009475'
nrhp_refs_all:
- '100009475'
name: Springfield High School
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 525 Mill Street
gers_id: 4b0705b5-ffc7-4fb7-ad88-dbaa4eabf438
status: finished
publishable: true
held_reason: null
lon: -123.0252426
lat: 44.0501816
eave_height_m: 8.9
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009475
  review: pipeline/manual-review/100009475-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100009475.py
model_file: models/oregon/lane/models-by-gers/4b0705b5-ffc7-4fb7-ad88-dbaa4eabf438.gltf
index: models/oregon/lane/index.yaml
---

# 100009475 — Springfield High School

525 Mill Street, Springfield, Lane County, Oregon.

Status **finished**. GERS `4b0705b5-ffc7-4fb7-ad88-dbaa4eabf438`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009475.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Detached 1938 shop (2nd contributing building) not in this GERS footprint -- not modelled
- Addition (1930s) height/fenestration not documented in substitutes; modelled at main height with same rhythm, labelled uncertain
- Front assumed west to Mill St (east side of Mill between D/E per substitute); verify in independent review

## Judge / review summary

independentReview: recorded (separate agent)
