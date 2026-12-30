---
nrhp_ref: '87001801'
nrhp_refs_all:
- '87001801'
name: Holy Rosary Church Rectory
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: 220 W. Main
gers_id: 629ced3d-1a61-4831-8ac6-cffaa0049235
status: finished
publishable: true
held_reason: null
lon: -111.0409957235294
lat: 45.67888481764706
eave_height_m: 9.27
total_height_m: 9.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001801
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 'MAJOR: Overture GERS polygon is the whole Holy Rosary complex (41x53m: church +
    rectory + annexes merged), not the rectory. Model is rectory only (10.3x13.2m) placed on the set-back
    east block of the polygon (front/north plane y=13.0), consistent with photo showing rectory set back
    east of foreground church; block identity is interpretation and needs coordinator/GIS review. Do not
    use polygon as…'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001801.py
model_file: models/montana/gallatin/models-by-gers/629ced3d-1a61-4831-8ac6-cffaa0049235.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.0409957235294
  lat: 45.67888481764706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/tierc-t2/phase1b.json
  footprint_wkb_hex: 01030000000100000011000000cc69053c9fc25bc01fe516a9e6d646402068603f9fc25bc05008d3e6eed64640007157afa2c25bc092c94ee4eed64640e21291aba2c25bc0d8800871e5d64640769e1d15a4c25bc043c13170e5d6464082bf0413a4c25bc0e1df5630e0d646403628f5c0a2c25bc0759f2d31e0d646409b38b9dfa1c25bc05211024ddfd646407edd8e15a1c25bc05211024ddfd64640c6c03a8e9fc25bc0635c16b8e1d64640692332079cc25bc0b65a71bbe1d646405d024b099cc25bc090fc1c7ae6d646403fd532639bc25bc025bcf37ae6d646406954e0649bc25bc03b06bf68ead64640b5ff5c8f9dc25bc011871167ead6464056e01a8e9dc25bc0b4a4eda9e6d64640cc69053c9fc25bc01fe516a9e6d64640
  bbox:
  - -111.0412648
  - 45.6786896
  - -111.0407341
  - 45.6791657
  index_anchor_offset_m: 11.33
---

# 87001801 — Holy Rosary Church Rectory

220 W. Main, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `629ced3d-1a61-4831-8ac6-cffaa0049235`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001801.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, brick church rectory
- built in the Neo-Gothic Revival style
- rectangular plan
- Gothic arched entrance marked by a small, crenelated overdoor protrusion
- facade is symmetrical
- central front entrance with a small, double hung, Gothic arched window above

## Footprint mismatch

MAJOR: Overture GERS polygon is the whole Holy Rosary complex (41x53m: church + rectory + annexes merged), not the rectory. Model is rectory only (10.3x13.2m) placed on the set-back east block of the polygon (front/north plane y=13.0), consistent with photo showing rectory set back east of foreground church; block identity is interpretation and needs coordinator/GIS review. Do not use polygon as rectory footprint.

## Gaps

- Rectory block identity within merged complex polygon is interpretation
- Side/rear fenestration rhythm inferred; low east connector in photo not modeled
- Roof form behind parapet inferred (low N-S gable from roof-axis text)
- Brick colour from B&W photo (dark brick)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
