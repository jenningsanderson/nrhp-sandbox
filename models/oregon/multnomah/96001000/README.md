---
nrhp_ref: '96001000'
nrhp_refs_all:
- '96001000'
name: Broadway Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 715 Morrison St., SW
gers_id: 6cd044e9-8468-4847-ac3a-d5788861ff24
status: finished
publishable: true
held_reason: null
lon: -122.67988803333333
lat: 45.51955230000001
eave_height_m: 38.3
total_height_m: 39.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001000.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001000.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001000
  review: pipeline/manual-review/96001000-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001000.py
model_file: models/oregon/multnomah/models-by-gers/6cd044e9-8468-4847-ac3a-d5788861ff24.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67988803333333
  lat: 45.51955230000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000dcb0b7de80ab5ec01f7ea3c27dc2464018e6a9b37fab5ec03552a51c82c24640c2a15cbf85ab5ec0e57adb4c85c2464050ccd5ea86ab5ec0d0a6d9f280c24640c2734a9b85ab5ec024bfd94180c24640dcb0b7de80ab5ec01f7ea3c27dc24640
  bbox:
  - -122.6801097
  - 45.5194629
  - -122.6796693
  - 45.519693
  index_anchor_offset_m: 2.83
---

# 96001000 — Broadway Building

715 Morrison St., SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `6cd044e9-8468-4847-ac3a-d5788861ff24`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001000.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Base/capital articulation schematic band; fire escape omitted
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
