---
nrhp_ref: '92001768'
nrhp_refs_all:
- '92001768'
name: House at 809 W. Watson
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 809 W. Watson
gers_id: 5ee58eea-4821-473c-872f-adcfe426ef78
status: finished
publishable: true
held_reason: null
lon: -109.4300618
lat: 47.0603936
eave_height_m: 4.82
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001768.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001768.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001768
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: Overture/OSM 8.71x13.67m rectangle fits stone house and is used as-is; front
    screened porch and rear infilled back porch are built proud of the rectangle (not in footprint).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/92001768.py
model_file: models/montana/fergus/models-by-gers/5ee58eea-4821-473c-872f-adcfe426ef78.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.4300618
  lat: 47.0603936
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000008c2fdae3855b5bc0bf620d17b98747407521567f845b5bc0e204a6d3ba8747401aa20a7f865b5bc0f20703cfbd87474032b08ee3875b5bc0cf656a12bc8747408c2fdae3855b5bc0bf620d17b9874740
  bbox:
  - -109.430169
  - 47.060336
  - -109.429962
  - 47.06048
  index_anchor_offset_m: 1.62
---

# 92001768 — House at 809 W. Watson

809 W. Watson, Lewistown, Fergus County, Montana.

Status **finished**. GERS `5ee58eea-4821-473c-872f-adcfe426ef78`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001768.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single story, roughly coursed stone residence is purely rectangular in plan
- narrow dimension of the shape parallel to the street
- hipped roof is interrupted by a single west-facing, gable-roofed dormer centered on the long axis of the roof ridge
- stucco-covered chimney that penetrates the north slope of the roof
- low-sloped, hipped porch roof extends from the center of the street elevation to shelter the entry door
- supported by two slender corner columns

## Footprint mismatch

Minor: Overture/OSM 8.71x13.67m rectangle fits stone house and is used as-is; front screened porch and rear infilled back porch are built proud of the rectangle (not in footprint).

## Gaps

- Photo handedness vs text west-facing dormer inconsistent between pp.1/3; text followed (dormer on SW slope)
- Porch wider/screened in photo than text center-porch description; photo width followed
- Rear infilled porch/window from text, not photographed
- Side third window toward rear inferred from equally-spaced text
- Overture ML height 4.82m between eave and ridge; heights by photo proportion

## Judge / review summary

_No judge/review summary recorded in index.yaml._
