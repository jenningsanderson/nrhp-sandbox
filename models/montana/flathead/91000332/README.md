---
nrhp_ref: '91000332'
nrhp_refs_all:
- '91000332'
name: Heller Building
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 140 Main St.
gers_id: 888c999b-83ff-49fe-adc8-9ba8689ddce7
status: finished
publishable: true
held_reason: null
lon: -114.31367568333333
lat: 48.197186450000004
eave_height_m: 7.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000332.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000332.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000332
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
  footprint_mismatch: 'Minor: Overture rotated rectangle 7.5m front (25ft, matches text) x 34.4m deep
    used; south-edge notch in polygon simplified to rectangle and rear lower portion split estimated.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000332.py
model_file: models/montana/flathead/models-by-gers/888c999b-83ff-49fe-adc8-9ba8689ddce7.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31367568333333
  lat: 48.197186450000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000006000000b05989d40f945cc0b12f7ebf3d194840e0675c3810945cc0d35b4de83f1948404717409d17945cc0bd0b4a873d1948404da9013917945cc09adf7a5e3b1948408a5759db14945cc0113eef213c194840b05989d40f945cc0b12f7ebf3d194840
  bbox:
  - -114.3139413
  - 48.1971243
  - -114.3134662
  - 48.1972628
  index_anchor_offset_m: 2.23
---

# 91000332 — Heller Building

140 Main St., Kalispell, Flathead County, Montana.

Status **finished**. GERS `888c999b-83ff-49fe-adc8-9ba8689ddce7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000332.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story brick commercial structure, built in Commercial style
- constructed on a 25' wide x 140' deep commercial lot
- white "wire cut" finish brick, laid in running bond, and contrasted by a red rusticated brick
- recessed storefront entry surrounded by full storefront-style windows, recessed upstairs entrance, and glass block clerestory
- iron I-beam, tied in with three iron rosettes, spans the storefront
- four, standard-sized windows, double-hung 1-over-l

## Footprint mismatch

Minor: Overture rotated rectangle 7.5m front (25ft, matches text) x 34.4m deep used; south-edge notch in polygon simplified to rectangle and rear lower portion split estimated.

## Gaps

- Side (party) walls mostly blank; two north-side upper windows inferred
- Rear annex/stair simplified from p.3; main/rear split depth estimated
- Signage lettering not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
