---
nrhp_ref: 02001638
nrhp_refs_all:
- 02001638
name: Beulah Methodist Episcopal Church
state: oregon
county: Polk
county_slug: polk
city: Falls City
address: 242 North Main
gers_id: 091dcf7b-836b-4337-b700-dfd34b8a175a
status: finished
publishable: true
held_reason: null
lon: -123.43174087777778
lat: 44.86622458888889
eave_height_m: 5.2
total_height_m: 13.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001638
  review: pipeline/manual-review/02001638-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 23.8x18.7m merged nave+west addition and wider than described nave; nave
    composed as eastern 9.8m strip + west addition inside envelope, tower SE
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02001638.py
model_file: models/oregon/polk/models-by-gers/091dcf7b-836b-4337-b700-dfd34b8a175a.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.43174087777778
  lat: 44.86622458888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000ea82b0099fdb5ec07d3ac379dd6e464085306dee9edb5ec045436beae16e4640539dc4d6a2db5ec069eb3b1ae26e46400cc050d1a2db5ec00ffc5ef9e26e46401d3fafd3a3db5ec033761d05e36e4640359886e1a3db5ec00a174dc2e06e4640ef92382ba2db5ec0816154ade06e46408369183ea2db5ec03ba759a0dd6e4640ea82b0099fdb5ec07d3ac379dd6e4640
  bbox:
  - -123.4318775
  - 44.8661339
  - -123.4315754
  - 44.8663031
  index_anchor_offset_m: 6.66
---

# 02001638 — Beulah Methodist Episcopal Church

242 North Main, Falls City, Polk County, Oregon.

Status **finished**. GERS `091dcf7b-836b-4337-b700-dfd34b8a175a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001638.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 23.8x18.7m merged nave+west addition and wider than described nave; nave composed as eastern 9.8m strip + west addition inside envelope, tower SE

## Gaps

- Render1 fix: tower enlarged/protruding with taller spire (was swallowed by nave roof), floating chimney relocated onto addition roof, addition ridge lowered; diamond tracery and louver slats simplified; addition porch posts simplified
- Nave/addition split estimated inside merged footprint (see mismatch)

## Judge / review summary

independentReview: recorded (separate agent)
