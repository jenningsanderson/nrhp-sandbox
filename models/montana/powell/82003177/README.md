---
nrhp_ref: '82003177'
nrhp_refs_all:
- '82003177'
name: Deer Lodge American Women's League Chapter House
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 802 Missouri Ave.
gers_id: 753b003c-270a-4346-ba19-e27700b25d42
status: finished
publishable: true
held_reason: null
lon: -112.72790727272726
lat: 46.39844845454545
eave_height_m: 3.98
total_height_m: 6.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003177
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
source_script: pipeline/manual/82003177.py
model_file: models/montana/powell/models-by-gers/753b003c-270a-4346-ba19-e27700b25d42.gltf
index: models/montana/powell/index.yaml
anchor:
  lon: -112.72790727272726
  lat: 46.39844845454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000b000000bebd6bd0972e5cc099b85510033347408962f206982e5cc07fa31d37fc32474006b8205b962e5cc00e30f31dfc3247409544f641962e5cc0718dcf64ff324740d767cefa942e5cc0001aa54bff324740efa99cf6942e5cc089b5f814003347406de525ff932e5cc0b939950c00334740cced5eee932e5cc0dbdb2dc90133474054556820962e5cc01dcbbbea0133474084d90418962e5cc028452bf702334740bebd6bd0972e5cc099b8551003334740
  bbox:
  - -112.728029
  - 46.398319
  - -112.727779
  - 46.398531
  index_anchor_offset_m: 2.89
---

# 82003177 — Deer Lodge American Women's League Chapter House

802 Missouri Ave., Deer Lodge, Powell County, Montana.

Status **finished**. GERS `753b003c-270a-4346-ba19-e27700b25d42`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003177.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- building is laid out in a basic cruciform plan with the gable roofs intersecting at the center
- overall measurements of the building are 52'x52'
- walls are finished in gray stucco; set on a concrete footing
- applied mock-half timbering on the gable ends, paired wooden support brackets for the gable overhangs, and decorative vergeboards with a spherical pendants placed at the apex
- heavy piers to support the porch roof, a wide chimney rising slightly above the roof at the center
- low planters set at the ends of the east and west wings, an emphasized water table which encircles the building

## Gaps

- FOOTPRINT MISMATCH: matched OSM footprint 19.2x23.4m L-shape/262m2 vs text 52x52ft (15.85m) cruciform; model follows text+photos, centered in footprint bbox. Coordinator verify join/extent.
- Arm widths (7.2m), eave/ridge, porch depth inferred from photos; no dimensions beyond 52ft square in text.
- WOMAN'S CLUB lettering, 8-light muntin grids, brackets/pendants simplified; stucco gray from text (B/W photos).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
