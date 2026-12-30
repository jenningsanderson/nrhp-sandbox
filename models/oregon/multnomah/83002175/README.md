---
nrhp_ref: '83002175'
nrhp_refs_all:
- '83002175'
name: Tanner, Albert H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2248 NW Johnson St.
gers_id: e358ed53-9aed-4940-9b07-a5a4ee6e61d2
status: finished
publishable: true
held_reason: null
lon: -122.69754986923077
lat: 45.52816059999999
eave_height_m: 6.8
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002175
  review: pipeline/manual-review/83002175-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002175.py
model_file: models/oregon/multnomah/models-by-gers/e358ed53-9aed-4940-9b07-a5a4ee6e61d2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69754986923077
  lat: 45.52816059999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000fadbf9d9a3ac5ec0ec3598e19ac34640dc943ce8a3ac5ec05cb7f75f9dc34640468a123ea5ac5ec07afeb4519dc34640946c7539a5ac5ec00faa1e7a9cc3464022dfa5d4a5ac5ec069ad68739cc346405e8429caa5ac5ec0c35ac6979ac34640469e7f16a6ac5ec06f5c6b949ac34640a5a6b805a6ac5ec0411251a797c346401723b7cba3ac5ec0b2857bc097c34640111ec8d5a3ac5ec04ca02d8c99c3464029047289a3ac5ec0a09e888f99c3464065c0fe90a3ac5ec04034f3e49ac34640fadbf9d9a3ac5ec0ec3598e19ac34640
  bbox:
  - -122.6976372
  - 45.5280656
  - -122.6974815
  - 45.5282402
  index_anchor_offset_m: 2.46
---

# 83002175 — Tanner, Albert H., House

2248 NW Johnson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e358ed53-9aed-4940-9b07-a5a4ee6e61d2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002175.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
