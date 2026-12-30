---
nrhp_ref: '96000998'
nrhp_refs_all:
- '96000998'
name: Public Service Building and Garage
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 920 6th Ave., SW
gers_id: 9fe037ec-eb95-4186-970a-9f88da03718d
status: finished
publishable: true
held_reason: null
lon: -122.67922920000001
lat: 45.51729314000001
eave_height_m: 37
total_height_m: 55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000998.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000998.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000998
  review: pipeline/manual-review/96000998-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000998.py
model_file: models/oregon/multnomah/models-by-gers/9fe037ec-eb95-4186-970a-9f88da03718d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67922920000001
  lat: 45.51729314000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000c939b18776ab5ec040fb912232c2464053e1743774ab5ec02481069b3ac246403c180c0973ab5ec069d9a4ec3ec24640c2cfc99c78ab5ec0381b86ea41c24640da9832cb79ab5ec0f2c2e7983dc246404ff16e1b7cab5ec0a3fc492135c2464084d382177dab5ec0b188618731c24640d2fa00497dab5ec0882359d130c2464016a3aeb577ab5ec0b9e177d32dc24640c939b18776ab5ec040fb912232c24640
  bbox:
  - -122.6795218
  - 45.5170235
  - -122.6788962
  - 45.5176366
  index_anchor_offset_m: 4.37
---

# 96000998 — Public Service Building and Garage

920 6th Ave., SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `9fe037ec-eb95-4186-970a-9f88da03718d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000998.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Separate Photos PDF not digitized; embedded Text photos viewed
- Unseen elevations inferred plain from footprint; secondary bay rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)
