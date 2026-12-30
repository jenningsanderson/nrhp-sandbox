---
nrhp_ref: '85000545'
nrhp_refs_all:
- '85000545'
name: US Post Office
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 100 W. 2nd St.
gers_id: 0b2edb65-d051-4962-b9fa-272c055df4a4
status: finished
publishable: true
held_reason: null
lon: -121.18464307692308
lat: 45.60229317692308
eave_height_m: 9.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000545
  review: pipeline/manual-review/85000545-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000545.py
model_file: models/oregon/wasco/models-by-gers/0b2edb65-d051-4962-b9fa-272c055df4a4.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18464307692308
  lat: 45.60229317692308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009cb525bcce4b5ec00c5e4fcf16cd46403e85121ccd4b5ec03a60b24c1acd46401efe9aacd14b5ec097cc0c761ecd4640c3393476d34b5ec034b7e79e1acd4640ac9b4132d34b5ec02e56d4601acd46400be6f91dd44b5ec00553286618cd4640f93889f7d24b5ec0fad8b85917cd464035ad5e8fd34b5ec0d1bb671316cd4640480a1b54d14b5ec0c6ff780a14cd46403c1ae2b3d04b5ec025d4676215cd46407e96427bd04b5ec0ae2d3c2f15cd4640dd5cfc6dcf4b5ec041cd357117cd46409cb525bcce4b5ec00c5e4fcf16cd4640
  bbox:
  - -121.1848216
  - 45.6021741
  - -121.1843939
  - 45.6024921
  index_anchor_offset_m: 5.48
---

# 85000545 — US Post Office

100 W. 2nd St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `0b2edb65-d051-4962-b9fa-272c055df4a4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000545.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)
