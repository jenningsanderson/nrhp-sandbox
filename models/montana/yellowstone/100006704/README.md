---
nrhp_ref: '100006704'
nrhp_refs_all:
- '100006704'
name: Billings Communal Mausoleum
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 1704 Central Ave.
gers_id: 83cbb1bc-52d9-4131-8dbc-c2f67340c4d7
status: finished
publishable: true
held_reason: null
lon: -108.5612102
lat: 45.7677798
eave_height_m: 4.68
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006704.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006704.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006704
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture footprint is a plain 11.9x38.1m N-S rectangle; evidence plan is
    cruciform. Chapel protrusion/portico modeled inside the rectangle (wings recessed west of chapel front),
    so model occupies footprint but wing east walls sit ~2.4m inside polygon east edge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100006704.py
model_file: models/montana/yellowstone/models-by-gers/83cbb1bc-52d9-4131-8dbc-c2f67340c4d7.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.5612102
  lat: 45.7677798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000b8cb7edde9235bc09d84d21742e24640a089b0e1e9235bc06760e4654de246407b4b395fec235bc097e4805d4de24640938d075bec235bc09d84d21742e24640b8cb7edde9235bc09d84d21742e24640
  bbox:
  - -108.561302
  - 45.767642
  - -108.561149
  - 45.767987
  index_anchor_offset_m: 3.96
---

# 100006704 — Billings Communal Mausoleum

1704 Central Ave., Billings, Yellowstone County, Montana.

Status **finished**. GERS `83cbb1bc-52d9-4131-8dbc-c2f67340c4d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006704.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- simple cruciform plan, comprised of a barrel-roofed chapel flanked on both sides by a long, flat-roofed crypt wing
- chapel features a modified temple front comprised of Tuscan columns and an entablature on both sides (one each) of a recessed entry
- two entablatures support either end of an arch parapet at the chapel's barrel roof
- exterior walls are finished by a smooth veneer stucco
- 330-crypt reinforced concrete facility
- austere, classical design - which featured a symmetrical cruciform (cross-shaped) plan, barrel-vaulted roof, and columned portico (Historic Montana)

## Footprint mismatch

Minor: Overture footprint is a plain 11.9x38.1m N-S rectangle; evidence plan is cruciform. Chapel protrusion/portico modeled inside the rectangle (wings recessed west of chapel front), so model occupies footprint but wing east walls sit ~2.4m inside polygon east edge.

## Gaps

- NO NOMINATION TEXT/PHOTOS: NPS pdfhost returns 'Unknown Asset' placeholder (fetched sequentially, viewed). Exterior photo search results were other mausoleums and were rejected; model from Historic Montana text + Red Lodge nomination comparative passage only.
- Barrel top 6.3m, chapel/wing split, window counts inferred; wing eave = Overture height 4.68m.
- Footprint rectangle vs cruciform plan (see footprintMismatch).
- Stained-glass memorial window placed at west chapel end (interior photos show it at far end); exterior visibility unverified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
