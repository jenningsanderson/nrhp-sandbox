---
nrhp_ref: '83004308'
nrhp_refs_all:
- '83004308'
name: Toole, John R., House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 1005 Gerald Ave.
gers_id: dbdfe18f-73f0-4783-81ca-18e14b035173
status: finished
publishable: true
held_reason: null
lon: -113.9963340923077
lat: 46.861640430769235
eave_height_m: 5.9
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004308
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: OSM footprint used as rooted (east front x11.7-13.4, portico protrusion
    to x18.5, south addition set back ~7m); split of main/west-addition roof planes at x=-3 is interpretation
    of text+photos, not a footprint edge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83004308.py
model_file: models/montana/missoula/models-by-gers/dbdfe18f-73f0-4783-81ca-18e14b035173.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.9963340923077
  lat: 46.861640430769235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d000000201ed324c27f5cc073220be24d6e47409a55e938c87f5cc0fca9f1d24d6e474088180a33c87f5cc028695952496e47407c597ff0c67f5cc07b67b455496e4740ffdb76ebc67f5cc0ad3f78a3456e4740c0f858b0c37f5cc0e8fb04ab456e4740dd561fb4c37f5cc01c4b0e8e486e47401f91007fc27f5cc070496991486e474014701981c27f5cc0f2f33a3d4a6e4740910a630bc17f5cc045f295404a6e474085e97b0dc17f5cc0af5a99f04b6e4740977fe321c27f5cc0f11b15ee4b6e4740201ed324c27f5cc073220be24d6e4740
  bbox:
  - -113.9965956
  - 46.8615002
  - -113.9961575
  - 46.8617518
  index_anchor_offset_m: 6.74
---

# 83004308 — Toole, John R., House

1005 Gerald Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `dbdfe18f-73f0-4783-81ca-18e14b035173`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83004308.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- imposing 2% story, wood framed, Neo-Classical residence
- major, two story portico on the front facade which is supported by Doric columns and fluted pilasters
- A lunette is set in the tympanum
- covered collonaded terrace on the north side of the building also serves as second story balcony
- A classical balustrade edges this balcony
- A Palladin window, common to the American Neoclassical style, graces the front facade

## Footprint mismatch

Minor: OSM footprint used as rooted (east front x11.7-13.4, portico protrusion to x18.5, south addition set back ~7m); split of main/west-addition roof planes at x=-3 is interpretation of text+photos, not a footprint edge.

## Gaps

- Eave 7.4m/ridge 10.6m inferred from 12-ft first floor + photos; Overture ML height 5.9m rejected as eave (flagged, not surveyed).
- West rear addition roof/window rhythm and south addition fenestration inferred from photos pp.9/11 (trees/fire escape obscure); fire escape not modeled.
- North terrace extent shortened to east/central portion per photo p.7; exact column count inferred.
- Interior photos pp.13,15,17 viewed in contact sheet, not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
