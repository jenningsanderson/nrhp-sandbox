---
nrhp_ref: '72001078'
nrhp_refs_all:
- '72001078'
name: Philomath College
state: oregon
county: Benton
county_slug: benton
city: Philomath
address: Main St.
gers_id: 8289af05-00d9-44cf-92ce-596b11215b06
status: finished
publishable: true
held_reason: null
lon: -123.37061946153845
lat: 44.541240384615385
eave_height_m: 8.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001078
  review: pipeline/manual-review/72001078-REVIEW.md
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
source_script: pipeline/manual/72001078.py
model_file: models/oregon/benton/models-by-gers/8289af05-00d9-44cf-92ce-596b11215b06.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.37061946153845
  lat: 44.541240384615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000097033dd4b6d75ec00b0e2f88484546407fc16ed8b6d75ec0cea78e554a454640060fd3beb9d75ec0fe2b2b4d4a4546401e51a1bab9d75ec03a92cb7f48454640d53c47e4bbd75ec06a16687748454640ed7e15e0bbd75ec0d0436d1b464546401e51a1bab9d75ec0a1bfd023464546401e51a1bab9d75ec09088299144454640677fa0dcb6d75ec060048d99444546404f3dd2e0b6d75ec0fa0ad28c45454640ebabab02b5d75ec0fa0ad28c45454640d369dd06b5d75ec0db8992904845464097033dd4b6d75ec00b0e2f8848454640
  bbox:
  - -123.370843
  - 44.541155
  - -123.370423
  - 44.541331
  index_anchor_offset_m: 1.09
---

# 72001078 — Philomath College

Main St., Philomath, Benton County, Oregon.

Status **finished**. GERS `8289af05-00d9-44cf-92ce-596b11215b06`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/72001078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
