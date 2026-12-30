---
nrhp_ref: '90001512'
nrhp_refs_all:
- '90001512'
name: Neuberger, Isaac, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 630 NW Alpine Ter.
gers_id: da8b5982-f603-4636-9a13-8129c05e5181
status: finished
publishable: true
held_reason: null
lon: -122.71057791333332
lat: 45.52734162666666
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001512
  review: pipeline/manual-review/90001512-REVIEW.md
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
source_script: pipeline/manual/90001512.py
model_file: models/oregon/multnomah/models-by-gers/da8b5982-f603-4636-9a13-8129c05e5181.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71057791333332
  lat: 45.52734162666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000b07be18478ad5ec0a334e5547cc346405dbf057e79ad5ec0698d412784c3464074886eac7aad5ec0bd2f78e283c34640aae3e7757aad5ec06a37555282c34640eb0088bb7aad5ec00b010a3f82c3464086ae44a07aad5ec0f3aace6a81c34640158035bd7aad5ec0ca2b216981c346402778f98c7aad5ec048af61e17fc346408669296a7aad5ec0adea9bea7fc34640d9507b5b7aad5ec05a34f8567fc3464015c8ec2c7aad5ec0542f09617fc3464074b91c0a7aad5ec0d7416f3b7ec34640b6d6bc4f7aad5ec0780b24287ec34640627c3d047aad5ec0c7246df47bc34640b07be18478ad5ec0a334e5547cc34640
  bbox:
  - -122.7106164
  - 45.5272203
  - -122.7104809
  - 45.5274705
  index_anchor_offset_m: 2.76
---

# 90001512 — Neuberger, Isaac, House

630 NW Alpine Ter., Portland, Multnomah County, Oregon.

Status **finished**. GERS `da8b5982-f603-4636-9a13-8129c05e5181`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001512.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
