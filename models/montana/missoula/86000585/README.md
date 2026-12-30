---
nrhp_ref: '86000585'
nrhp_refs_all:
- '86000585'
name: Saint John the Baptist Catholic Church
state: montana
county: Missoula
county_slug: missoula
city: Frenchtown
address: Mullan Rd.
gers_id: 3b276a44-7028-44b6-b52f-e7554942e27f
status: finished
publishable: true
held_reason: null
lon: -114.2284885888889
lat: 47.01306626666667
eave_height_m: 7.08
total_height_m: 18.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000585.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000585.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000585
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000585.py
model_file: models/montana/missoula/models-by-gers/3b276a44-7028-44b6-b52f-e7554942e27f.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.2284885888889
  lat: 47.01306626666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000055617d4da08e5cc01eec037fae8147406baee474a38e5cc068ca4e3fa88147401f060484a08e5cc04ceb257ca58147408c248b459d8e5cc0677627e9ab814740df1f4a0f9e8e5cc0cb97bca6ac81474038995d9c9d8e5cc0c5a63a89ad814740730a97fa9e8e5cc0ad0210d2ae8147400266be839f8e5cc0b9ca6ec1ad81474055617d4da08e5cc01eec037fae814740
  bbox:
  - -114.2287266
  - 47.0128627
  - -114.2283491
  - 47.0131476
  index_anchor_offset_m: 7.94
---

# 86000585 — Saint John the Baptist Catholic Church

Mullan Rd., Frenchtown, Missoula County, Montana.

Status **finished**. GERS `3b276a44-7028-44b6-b52f-e7554942e27f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000585.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story, Greek Revival, ecclesiastical style wood frame church
- sheathed in beveled lap siding
- rose stained glass window is located above the main entrance at the same height as the eaves
- five tall, fixed, 32-light stained glass arched windows
- three-tiered wooden bell tower rises above the gabled roof
- Doric pilaster corner boards

## Gaps

- Tower/cross height 18.05m photo proportion; placeholder total 15.06m low, Overture ML 7.08m approx eave.
- Extension east window inferred; belfry openings dark insets (open belfry approximated).
- Wheelchair ramp simplified slab.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
