---
nrhp_ref: '88001283'
nrhp_refs_all:
- '88001283'
name: Goff House
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: 115 N. Fifth
gers_id: 816176c8-8c92-464d-b4cf-70f9fb24ba5b
status: finished
publishable: true
held_reason: null
lon: -114.162104
lat: 46.24740904285714
eave_height_m: 5.38
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001283.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001283.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001283
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: OSM polygon 17.3x9.5m (rotated ~5deg) includes front porch + rear infilled porch;
    main/porch/rear split inside it is interpretation. Overture height 5.38m read as eave; 12/12 pitch
    gives ridge 9.4m (manifest total 7.47m rejected as too low).
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/88001283.py
model_file: models/montana/ravalli/models-by-gers/816176c8-8c92-464d-b4cf-70f9fb24ba5b.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.162104
  lat: 46.24740904285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000004660ac6f608a5cc0969e9f98ab1f4740da4af95a618a5cc0906b9e7eab1f4740f87aad3a618a5cc05c02f04fa91f47400002d6aa5d8a5cc0b58f70b5a91f47400030e8ce5d8a5cc019d9df23ac1f474063be7273608a5cc05b3e37d9ab1f47404660ac6f608a5cc0969e9f98ab1f4740
  bbox:
  - -114.1621921
  - 46.2473545
  - -114.161967
  - 46.2474408
  index_anchor_offset_m: 2.52
---

# 88001283 — Goff House

115 N. Fifth, Hamilton, Ravalli County, Montana.

Status **finished**. GERS `816176c8-8c92-464d-b4cf-70f9fb24ba5b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001283.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The Daniel Goff home is a two story, wood frame building with steep pitched 12/12 cross gable plan with a full width front porch
- Siding is narrow 3 inch exposure clapboard with vertical corner trim
- The full width front porch is supported by Doric columns
- On the south side is a two-story angle bay with a balustrade above
- Gable ends have an imbricated shingle detail that begins above the second floor windows
- There is a diamond pattern fixed glass lite in the attic

## Footprint mismatch

OSM polygon 17.3x9.5m (rotated ~5deg) includes front porch + rear infilled porch; main/porch/rear split inside it is interpretation. Overture height 5.38m read as eave; 12/12 pitch gives ridge 9.4m (manifest total 7.47m rejected as too low).

## Gaps

- North cross-gable inferred from cross-gable plan (only south/east in photo)
- Stained-glass sash location not identifiable in B/W photo; not singled out
- Handicap ramp (text) omitted; outbuilding 115-1/2 excluded as separate resource
- Balustrade above south bay approximated at bay top

## Judge / review summary

_No judge/review summary recorded in index.yaml._
