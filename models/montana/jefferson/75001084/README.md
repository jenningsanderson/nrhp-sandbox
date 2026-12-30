---
nrhp_ref: '75001084'
nrhp_refs_all:
- '75001084'
name: Fraternity Hall
state: montana
county: Jefferson
county_slug: jefferson
city: Elkhorn
address: Main St.
gers_id: 4872116e-28b0-40b0-9ff9-e69b3c832f15
status: finished
publishable: true
held_reason: null
lon: -111.94617559999999
lat: 46.275114759999994
eave_height_m: 4.01
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001084.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001084.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001084
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'OSM footprint 10.2x23.0m vs nominated 28x72ft (8.5x21.9m): model uses evidence
    width 8.6m centred on footprint front edge, length 22.0m inward, side walls inside polygon. Overture
    ML height 4.01m rejected vs HABS section dims (eave 7.4m, ridge 10.0m, false-front crest 10.4m).'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/75001084.py
model_file: models/montana/jefferson/models-by-gers/4872116e-28b0-40b0-9ff9-e69b3c832f15.gltf
index: models/montana/jefferson/index.yaml
anchor:
  lon: -111.94617559999999
  lat: 46.275114759999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000f365587b8efc5bc08fadc2c13923474069345e5f90fc5bc048ed8f4138234740dbf813958dfc5bc09fbb13a23223474041de61c98bfc5bc0fd19396634234740f365587b8efc5bc08fadc2c139234740
  bbox:
  - -111.9463118
  - 46.2749827
  - -111.9460319
  - 46.2752001
  index_anchor_offset_m: 2.16
---

# 75001084 — Fraternity Hall

Main St., Elkhorn, Jefferson County, Montana.

Status **finished**. GERS `4872116e-28b0-40b0-9ff9-e69b3c832f15`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001084.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story frame building with false front and ornate balcony
- overall dimensions are approximately 28 feet by 72 feet
- foundation is native stone, rubble construction and exterior walls are of lapped horizontal siding
- ornate neo-classical cantilevered balcony and simulated pilaster and arch treatment above the eaves lines
- band of vertical siding between the first and second floors
- hip roof of hand split wood shakes is concealed behind the false front

## Footprint mismatch

OSM footprint 10.2x23.0m vs nominated 28x72ft (8.5x21.9m): model uses evidence width 8.6m centred on footprint front edge, length 22.0m inward, side walls inside polygon. Overture ML height 4.01m rejected vs HABS section dims (eave 7.4m, ridge 10.0m, false-front crest 10.4m).

## Gaps

- Overture ML height 4.01m incompatible with two tall floors; HABS section dimensions used instead
- Footprint wider than nominated dimensions (see footprintMismatch)
- Balcony ornament simplified to platform/brackets/balusters/posts; no carved detail
- Rear fenestration from HABS east elevation only; interior stage/lodge rooms not modeled
- Weathered wood colour inferred from B&W photo; no colour source

## Judge / review summary

_No judge/review summary recorded in index.yaml._
