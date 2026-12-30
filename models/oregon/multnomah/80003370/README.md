---
nrhp_ref: '80003370'
nrhp_refs_all:
- '80003370'
name: Mock, John, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4333 N. Willamette Blvd.
gers_id: a0ca969a-6275-4a7c-9ad5-aaad943fb5bc
status: finished
publishable: true
held_reason: null
lon: -122.71205315714285
lat: 45.57567221428571
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003370.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003370.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003370
  review: pipeline/manual-review/80003370-REVIEW.md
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
source_script: pipeline/manual/80003370.py
model_file: models/oregon/multnomah/models-by-gers/a0ca969a-6275-4a7c-9ad5-aaad943fb5bc.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71205315714285
  lat: 45.57567221428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000008602b68391ad5ec0d0be4ddaafc9464027e3738291ad5ec08dddf41db2c94640319cc65194ad5ec004560e2db2c946401f8df96f94ad5ec0b38300cfacc94640625ae55391ad5ec0e90c8cbcacc946402dba505491ad5ec0a63fa0d8afc946408602b68391ad5ec0d0be4ddaafc94640
  bbox:
  - -122.7121849
  - 45.575584
  - -122.7119951
  - 45.57575
  index_anchor_offset_m: 5.2
---

# 80003370 — Mock, John, House

4333 N. Willamette Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a0ca969a-6275-4a7c-9ad5-aaad943fb5bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003370.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
