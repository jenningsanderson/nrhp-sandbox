---
nrhp_ref: '11001064'
nrhp_refs_all:
- '11001064'
name: Livingston, C.J., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 407 NW. Albemarle Terr.
gers_id: 55e8a771-3807-4429-9959-066c6751e863
status: finished
publishable: true
held_reason: null
lon: -122.7054096
lat: 45.52655036875
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11001064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11001064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11001064
  review: pipeline/manual-review/11001064-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/11001064.py
model_file: models/oregon/multnomah/models-by-gers/55e8a771-3807-4429-9959-066c6751e863.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7054096
  lat: 45.52655036875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000010000000055669e624ad5ec0a2ac29da66c34640f93482e824ad5ec0422e275767c346406aea2bfe25ad5ec0b9a6406667c34640406b7efc25ad5ec0ae122c0e67c34640e003858b26ad5ec09cd54c0867c3464022c5008926ad5ec0fb534f8b66c34640f29c88d926ad5ec0a855f48766c34640d455cbe726ad5ec09d0fcf1264c3464099caec3d26ad5ec0d3985a0064c34640a5ebd33b26ad5ec0c70446a863c3464088c4f30824ad5ec0e57915be63c3464082a8fb0024ad5ec0ba7e66b565c34640b88dab3624ad5ec0fc3fe2b265c34640350bb43b24ad5ec066c28aae66c346409a74006924ad5ec08a6a5bde66c34640055669e624ad5ec0a2ac29da66c34640
  bbox:
  - -122.7054996
  - 45.5264788
  - -122.7053225
  - 45.526593
  index_anchor_offset_m: 3.77
---

# 11001064 — Livingston, C.J., House

407 NW. Albemarle Terr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `55e8a771-3807-4429-9959-066c6751e863`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11001064.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded nomination photos in Text PDF viewed instead

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
