---
nrhp_ref: '89001861'
nrhp_refs_all:
- '89001861'
name: Klamath Falls City Hall
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 226 S. 5th St.
gers_id: 1487ee28-85d8-45d5-ab5c-1492d38a9771
status: finished
publishable: true
held_reason: null
lon: -121.78208620000001
lat: 42.222972
eave_height_m: 9.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001861
  review: pipeline/manual-review/89001861-REVIEW.md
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
source_script: pipeline/manual/89001861.py
model_file: models/oregon/klamath/models-by-gers/1487ee28-85d8-45d5-ab5c-1492d38a9771.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.78208620000001
  lat: 42.222972
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a6b73f170d725ec0d998d711871c4540a7052ffa0a725ec083a279008b1c4540feb4519d0e725ec05182fe428f1c4540fd6662ba10725ec0a7785c548b1c4540a6b73f170d725ec0d998d711871c4540
  bbox:
  - -121.782271
  - 42.222872
  - -121.78192
  - 42.223122
  index_anchor_offset_m: 2.87
---

# 89001861 — Klamath Falls City Hall

226 S. 5th St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `1487ee28-85d8-45d5-ab5c-1492d38a9771`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001861.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
