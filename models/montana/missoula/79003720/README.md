---
nrhp_ref: '79003720'
nrhp_refs_all:
- '79003720'
- '90000654'
name: Higgins Block
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 202 N. Higgins Ave.
gers_id: 83c9d970-6bea-4d05-993f-9fba135d09c7
status: finished
publishable: true
held_reason: null
lon: -113.99381504444445
lat: 46.871504188888885
eave_height_m: 6.5
total_height_m: 19.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003720
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint polygon 35.6x30.0m used as-is; larger than original 100x90ft (30.5x27.4m)
    consistent with 1911 east addition, SE notch modeled. Tower at west corner where street facades meet.
    HEIGHT FLAG: manifest eave 6.5m is area-default (no Overture height) and incompatible with three tall
    stories in Photo p.1; cornice/eave 13.2m, dome/finial total 19.9m by photo proportion.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79003720.py
model_file: models/montana/missoula/models-by-gers/83c9d970-6bea-4d05-993f-9fba135d09c7.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99381504444445
  lat: 46.871504188888885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000a66494c2977f5cc03982af43906f4740f04284c99e7f5cc0d2aa9674946f474019e76f42a17f5cc09a82eb408c6f474076ee2c309a7f5cc0310cb32b886f4740c3d32b65997f5cc0897956d28a6f4740fea325459a7f5cc06bbccf4c8b6f474052ea37b8997f5cc0e761b2028d6f47404199ebd9987f5cc0ca62ac808c6f4740a66494c2977f5cc03982af43906f4740
  bbox:
  - -113.9942175
  - 46.8713431
  - -113.9936377
  - 46.871718
  index_anchor_offset_m: 8.94
---

# 79003720 — Higgins Block

202 N. Higgins Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `83c9d970-6bea-4d05-993f-9fba135d09c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003720.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- situated on the corner of Higgins Avenue and Main Street
- dimensions over all is 100 x 90 feet
- largest three-story structure in Montana
- materials used in the construction of the exterior are native granite, pressed brick, terra cotta and iron
- walls of the bank for a distance of thirty feet along each street ... built entirely of granite, ashlar laid in colored mortar
- belt courses of finely cut granite and brown sandstone

## Footprint mismatch

Footprint polygon 35.6x30.0m used as-is; larger than original 100x90ft (30.5x27.4m) consistent with 1911 east addition, SE notch modeled. Tower at west corner where street facades meet. HEIGHT FLAG: manifest eave 6.5m is area-default (no Overture height) and incompatible with three tall stories in Photo p.1; cornice/eave 13.2m, dome/finial total 19.9m by photo proportion.

## Gaps

- Terra cotta leaf/scroll dado carving and rusticated stone texture simplified to belt-course bands/ashlar texture.
- 1955 aluminum storefront alterations simplified; sign lettering not modeled.
- Rear/common-wall north and SE notch elevations inferred regular paired windows - not photographed.
- 1911 east addition lighter brick not separately colored (single wall material).
- Heights by photo proportion; no height dimensions in text.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
