---
nrhp_ref: '98001296'
nrhp_refs_all:
- '98001296'
name: Furst, John, House
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: 1403 W. Third St.
gers_id: b2067bf4-a04e-401c-89ab-1dd9e81859d7
status: finished
publishable: true
held_reason: null
lon: -112.97231280000001
lat: 46.131299999999996
eave_height_m: 4.26
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001296.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001296.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001296
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'OSM footprint 10.1x18.9m, long axis NNW-SSE: long front faces ENE and gable ends
    NNW/SSE, rotated ~70deg from text north/east/west labels and larger than typical bungalow plan. Model
    rooted in polygon (front=long ENE side, chimney end=NNW gable=text east); rotation/size flagged, not
    hidden. Heights Overture-rooted (eave 4.3m, ridge 8.3m).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98001296.py
model_file: models/montana/deer_lodge/models-by-gers/b2067bf4-a04e-401c-89ab-1dd9e81859d7.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.97231280000001
  lat: 46.131299999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000007db262b83a3e5cc05abdc3edd0104740ca1b60e63b3e5cc0b0e76b96cb1047406b6116da393e5cc0b6d8edb3ca1047401ff818ac383e5cc060ae450bd01047407db262b83a3e5cc05abdc3edd0104740
  bbox:
  - -112.972406
  - 46.131186
  - -112.972209
  - 46.131376
  index_anchor_offset_m: 2.14
---

# 98001296 — Furst, John, House

1403 W. Third St., Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `b2067bf4-a04e-401c-89ab-1dd9e81859d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001296.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2-story John Furst House
- side-gable bungalow form
- original wood clapboard siding, and asphalt shingles
- engaged front porch with large, battered pier supporting wood porch columns
- exposed rafter tails; brackets; knee braces
- central gabled dormer projects from the north slope; three short, 1-over-1 double-hung windows

## Footprint mismatch

OSM footprint 10.1x18.9m, long axis NNW-SSE: long front faces ENE and gable ends NNW/SSE, rotated ~70deg from text north/east/west labels and larger than typical bungalow plan. Model rooted in polygon (front=long ENE side, chimney end=NNW gable=text east); rotation/size flagged, not hidden. Heights Overture-rooted (eave 4.3m, ridge 8.3m).

## Gaps

- Footprint orientation/size vs text cardinal labels (see footprintMismatch); verify join/orientation in OSM
- Porch enclosure glazing simplified to grouped multi-light bays; French-door sidelight detail approximate
- Brick chimneys use accent colour (no brick texture on chimney boxes)
- Outbuilding/garage at rear not modeled (separate structure, outside footprint)
- Clapboard colour inferred from B&W photos

## Judge / review summary

_No judge/review summary recorded in index.yaml._
