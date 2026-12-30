---
nrhp_ref: '98001123'
nrhp_refs_all:
- '98001123'
name: Stellmacher, Gus and Emma, Farmstead
state: oregon
county: Linn
county_slug: linn
city: Tangent
address: 32404 Tangent Loop
gers_id: d4d0e1b9-150c-4311-b27d-73af58e62e38
status: finished
publishable: true
held_reason: null
lon: -123.09446997272727
lat: 44.524544181818186
eave_height_m: 6.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001123
  review: pipeline/manual-review/98001123-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint includes wings/additions/garage as noted in evidence; uniform eave is
    massing approximation
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/98001123.py
model_file: models/oregon/linn/models-by-gers/d4d0e1b9-150c-4311-b27d-73af58e62e38.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.09446997272727
  lat: 44.524544181818186
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000008e72d5e10dc65ec012f6ed24224346409053cfdd09c65ec00690ebf021434640cbf852d309c65ec071f8eea0234346404e4a9c700ac65ec0417452a9234346404212ac600ac65ec00af9fb2026434640a74a4a300bc65ec099b3e32b264346401eac5a2d0bc65ec081fb4b9c26434640d095ad9a0cc65ec04b72c0ae26434640d0acb6ac0cc65ec04dda54dd23434640345882d60dc65ec0c4526eec234346408e72d5e10dc65ec012f6ed2422434640
  bbox:
  - -123.0945973
  - 44.5244733
  - -123.0943497
  - 44.524618
  index_anchor_offset_m: 2.88
---

# 98001123 — Stellmacher, Gus and Emma, Farmstead

32404 Tangent Loop, Tangent, Linn County, Oregon.

Status **finished**. GERS `d4d0e1b9-150c-4311-b27d-73af58e62e38`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001123.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint includes wings/additions/garage as noted in evidence; uniform eave is massing approximation

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
