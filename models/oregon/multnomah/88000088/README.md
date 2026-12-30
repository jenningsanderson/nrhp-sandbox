---
nrhp_ref: '88000088'
nrhp_refs_all:
- '88000088'
name: Jones, Dr. Noble Wiley, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2187 SW Market St. Dr.
gers_id: cc817293-d91d-4a54-ba2a-d070d4a377b8
status: finished
publishable: true
held_reason: null
lon: -122.69695871875
lat: 45.5185424125
eave_height_m: 6.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000088
  review: pipeline/manual-review/88000088-REVIEW.md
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
source_script: pipeline/manual/88000088.py
model_file: models/oregon/multnomah/models-by-gers/cc817293-d91d-4a54-ba2a-d070d4a377b8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69695871875
  lat: 45.5185424125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000010000000da0fc2ed9aac5ec0e1c84d1e60c24640c817fe1d9bac5ec05ea27a6b60c246402e0e1df19aac5ec07b736ec960c24640696be9769bac5ec0b6e7436161c24640d38ed1f09cac5ec0c2058f2562c24640bb044c859dac5ec0bd4e8f1260c24640330dd4739cac5ec0b791578c5fc24640682096cd9cac5ec0cae8dbdd5ec246407cdc12149aac5ec09038bfbc5bc24640051fdece99ac5ec0e2a6abe05cc2464070a7be3d99ac5ec0532e43d25dc246408e4aa07799ac5ec0d007701f5ec246408e9257e798ac5ec094bb74385fc246407017505e9aac5ec03f6f2a5261c246403abcd6949aac5ec06f97a20161c24640da0fc2ed9aac5ec0e1c84d1e60c24640
  bbox:
  - -122.6971143
  - 45.5184246
  - -122.6968325
  - 45.5186202
  index_anchor_offset_m: 1.95
---

# 88000088 — Jones, Dr. Noble Wiley, House

2187 SW Market St. Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cc817293-d91d-4a54-ba2a-d070d4a377b8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000088.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
