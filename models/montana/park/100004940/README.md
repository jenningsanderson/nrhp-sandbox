---
nrhp_ref: '100004940'
nrhp_refs_all:
- '100004940'
name: Bottler, Frederick and Josephine, House
state: montana
county: Park
county_slug: park
city: Emigrant
address: 2725 US 89 South
gers_id: eaae181f-0dd5-4b74-950e-befdc26fb700
status: finished
publishable: true
held_reason: null
lon: -110.78527060000002
lat: 45.32879440000001
eave_height_m: 5.14
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004940
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: footprint 11.9x12.6m rectangle fits house; eave 5.6/ridge 8.6m by photo
    proportion vs Overture ML 5.14/7.34m (low for steep gables).'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004940.py
model_file: models/montana/park/models-by-gers/eaae181f-0dd5-4b74-950e-befdc26fb700.gltf
index: models/montana/park/index.yaml
anchor:
  lon: -110.78527060000002
  lat: 45.32879440000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000fc7266bb42b25bc0cc608c4814aa4640096f0f4240b25bc061aa99b514aa46402c45f29540b25bc05951836918aa46401f49490f43b25bc0c40776fc17aa4640fc7266bb42b25bc0cc608c4814aa4640
  bbox:
  - -110.785343
  - 45.328744
  - -110.785172
  - 45.32887
  index_anchor_offset_m: 1.73
---

# 100004940 — Bottler, Frederick and Josephine, House

2725 US 89 South, Emigrant, Park County, Montana.

Status **finished**. GERS `eaae181f-0dd5-4b74-950e-befdc26fb700`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004940.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- gable-front-and-wing, Free Classic Queen Anne style residence
- jumble of rooflines typical of the Queen Anne style
- boxed cornices and minimalist detailing
- After a fire destroyed that home in 1904, they rebuilt

## Footprint mismatch

Minor: footprint 11.9x12.6m rectangle fits house; eave 5.6/ridge 8.6m by photo proportion vs Overture ML 5.14/7.34m (low for steep gables).

## Gaps

- NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG); sculpted from SHPO/Historic Montana nomination-derived text + 2019 nomination SE-facade photo viewed
- Side/rear fenestration and chimney inferred; only SE facade photographed
- Wing depth split within rectangular footprint is interpretation of photo

## Judge / review summary

_No judge/review summary recorded in index.yaml._
