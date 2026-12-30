---
nrhp_ref: '94000882'
nrhp_refs_all:
- '94000882'
name: Federal Building
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 247 First Ave. E.
gers_id: 8896236e-19f7-442a-8b0d-51f39caab819
status: finished
publishable: true
held_reason: null
lon: -114.31082378
lat: 48.1964322
eave_height_m: 9.16
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000882.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000882.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000882
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000882.py
model_file: models/montana/flathead/models-by-gers/8896236e-19f7-442a-8b0d-51f39caab819.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31082378
  lat: 48.1964322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000ecccf396e1935cc02c39382229194840a646e867ea935cc0165ffe5426194840dc03beece8935cc0565348e81d194840c381902ce0935cc0480fe8f120194840ecccf396e1935cc02c39382229194840
  bbox:
  - -114.311182
  - 48.1962252
  - -114.3105575
  - 48.1965678
  index_anchor_offset_m: 4.91
---

# 94000882 — Federal Building

247 First Ave. E., Kalispell, Flathead County, Montana.

Status **finished**. GERS `8896236e-19f7-442a-8b0d-51f39caab819`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000882.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- excellent example of the Colonial Revival style
- double-hung first-floor windows with nine lights in each sash, semi-circular fanlights, sidelights, and consoles and springing stones
- overall symmetry of the building's 5-bay plan
- dentils under the cornice, and the flat roof surmounted by a balustrade
- The second-floor windows are paired
- Corbelling of the bricks is used to created pilasters in slight relief, with corbelled capitals

## Gaps

- FOOTPRINT MISMATCH: Overture/OSM plain 41x29m rectangle merges the 1917 main block with rear additions; model divides it into main block (west 24.5m), SE one-story wing and NE two-story block inside the footprint - division inferred from photos pp.3,5,11, not surveyed. Text dates rear additions inconsistently (1978 two-story rear addition; 1965 rear + central addition).
- Heights: cornice 9.4m, balustrade 10.05m, SE wing 6.2m, NE block 8.6m by photo proportion; Overture 9.16m taken as approx. cornice.
- Brick color buff-red from B/W photo tone only; nine-light sash divisions simplified; awnings (historic photo, text) not modeled.
- East/rear fenestration of additions partly inferred; ramp simplified to slab + rail.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
