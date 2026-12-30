---
nrhp_ref: '85003453'
nrhp_refs_all:
- '85003453'
name: Tower, Maj. Morton, House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 486 Schetter Ave.
gers_id: 92fa0167-465a-4a55-8e8e-b38bebbb8286
status: finished
publishable: true
held_reason: null
lon: -124.27526786666665
lat: 43.39428755555556
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003453
  review: pipeline/manual-review/85003453-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85003453.py
model_file: models/oregon/coos/models-by-gers/92fa0167-465a-4a55-8e8e-b38bebbb8286.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.27526786666665
  lat: 43.39428755555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000033f6ca619c115fc09ff9e64878b24540d9791b9b9d115fc0e6d3be1479b24540324f53709d115fc0d44e289f79b24540c61ffb0f9f115fc09e071cae7ab2454037a79201a0115fc0044fc69d77b2454079e173cc9e115fc07cb372d476b2454085306dee9e115fc052aa8e6676b2454009a2934a9d115fc0cab2165575b2454033f6ca619c115fc09ff9e64878b24540
  bbox:
  - -124.275391
  - 43.3942057
  - -124.2751698
  - 43.3943689
  index_anchor_offset_m: 1.04
---

# 85003453 — Tower, Maj. Morton, House

486 Schetter Ave., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `92fa0167-465a-4a55-8e8e-b38bebbb8286`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003453.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
