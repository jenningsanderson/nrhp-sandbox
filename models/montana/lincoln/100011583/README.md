---
nrhp_ref: '100011583'
nrhp_refs_all:
- '100011583'
name: Fortin Ranch House
state: montana
county: Lincoln
county_slug: lincoln
city: Trego
address: 191 Ant Flat Road
gers_id: 00e6a772-ab44-488e-bdc1-eaca2910f9bc
status: finished
publishable: true
held_reason: null
lon: -114.86288328
lat: 48.70917824
eave_height_m: 2.79
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011583
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: Footprint parallelogram 10.1x12.81m fits house+porch well; front taken as the SW
    short edge (width matches photo proportion) - orientation inferred, could be mirrored NE if road frontage
    proves otherwise. Porch/main split (2.6m/10.2m) is interpretation.
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100011583.py
model_file: models/montana/lincoln/models-by-gers/00e6a772-ab44-488e-bdc1-eaca2910f9bc.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -114.86288328
  lat: 48.70917824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000071d696f03ab75cc041fcb26ac65a48401202a89839b75cc084aff902c45a4840c628194a37b75cc0c4509841c65a484025fd07a238b75cc0829d51a9c85a484071d696f03ab75cc041fcb26ac65a4840
  bbox:
  - -114.8629724
  - 48.7091068
  - -114.8627496
  - 48.7092487
  index_anchor_offset_m: 1.64
---

# 100011583 — Fortin Ranch House

191 Ant Flat Road, Trego, Lincoln County, Montana.

Status **finished**. GERS `00e6a772-ab44-488e-bdc1-eaca2910f9bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100011583.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- build this front-gabled National style farmhouse
- the Fortins' white house has become a local landmark

## Footprint mismatch

Footprint parallelogram 10.1x12.81m fits house+porch well; front taken as the SW short edge (width matches photo proportion) - orientation inferred, could be mirrored NE if road frontage proves otherwise. Porch/main split (2.6m/10.2m) is interpretation.

## Gaps

- NPS Text and Photos PDFs both return a 150x90 not-digitized placeholder PNG (1965 bytes) - no nomination text/photos via pdfhost; sculpted from Historic Montana text + front photograph viewed, labelled as such
- Only the front elevation was seen; side/rear fenestration is regular inferred farmhouse pattern
- Front orientation (SW) inferred from footprint width, not confirmed against Ant Flat Road frontage
- Heights by photo proportion; Overture ML height 2.79m rejected as impossible for two storeys
- Left porch bay was tarped/screened in photo; modeled open with posts
- Construction date sources differ (by 1911 Historic Montana; 1915 reel-scout) - not resolved

## Judge / review summary

_No judge/review summary recorded in index.yaml._
