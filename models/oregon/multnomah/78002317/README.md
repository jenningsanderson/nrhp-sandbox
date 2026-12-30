---
nrhp_ref: '78002317'
nrhp_refs_all:
- '78002317'
name: Holt-Saylor-Liberto House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3625 SW Condor
gers_id: 7671b557-ce15-4b99-8523-2da0da3d9948
status: finished
publishable: true
held_reason: null
lon: -122.67930424444444
lat: 45.49683015555556
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002317
  review: pipeline/manual-review/78002317-REVIEW.md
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
source_script: pipeline/manual/78002317.py
model_file: models/oregon/multnomah/models-by-gers/7671b557-ce15-4b99-8523-2da0da3d9948.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67930424444444
  lat: 45.49683015555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001bd0775c79ab5ec03bdf4f8d97bf464004d9fc0978ab5ec0fa1dd48f97bf46408d77ec0c78ab5ec040aabc789abf4640c139234a7bab5ec099ad06729abf464002fb9e477bab5ec0fa79f8d797bf46408c6e18607aab5ec023f9a5d997bf4640f7ae415f7aab5ec0ad6c1ff296bf46408610a15b79ab5ec0d6ebccf396bf46401bd0775c79ab5ec03bdf4f8d97bf4640
  bbox:
  - -122.6794
  - 45.496794
  - -122.6792016
  - 45.4969016
  index_anchor_offset_m: 3.44
---

# 78002317 — Holt-Saylor-Liberto House

3625 SW Condor, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7671b557-ce15-4b99-8523-2da0da3d9948`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002317.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
