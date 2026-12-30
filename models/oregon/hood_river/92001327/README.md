---
nrhp_ref: '92001327'
nrhp_refs_all:
- '92001327'
name: Ries--Thompson House
state: oregon
county: Hood River
county_slug: hood_river
city: Parkdale
address: 4993 Baseline Rd.
gers_id: c174b28d-ceab-469c-98e1-b0302d751671
status: finished
publishable: true
held_reason: null
lon: -121.59601785714287
lat: 45.518813557142856
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001327
  review: pipeline/manual-review/92001327-REVIEW.md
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
source_script: pipeline/manual/92001327.py
model_file: models/oregon/hood_river/models-by-gers/c174b28d-ceab-469c-98e1-b0302d751671.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.59601785714287
  lat: 45.518813557142856
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000b8ec6bb823665ec0f54e609566c2464070de495524665ec07649e6a26bc2464004ac55bb26665ec0b75219106bc2464087d2286e26665ec0308feb9568c24640462b52bc25665ec041fadcbf68c246400b13a16c25665ec0de825b2d66c24640b8ec6bb823665ec0f54e609566c24640
  bbox:
  - -121.596114
  - 45.5187432
  - -121.5959302
  - 45.5189098
  index_anchor_offset_m: 4.9
---

# 92001327 — Ries--Thompson House

4993 Baseline Rd., Parkdale, Hood River County, Oregon.

Status **finished**. GERS `c174b28d-ceab-469c-98e1-b0302d751671`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001327.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
