---
nrhp_ref: '04000266'
nrhp_refs_all:
- '04000266'
name: Missoula Mercantile Warehouse
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 221, 229 and 231 E. Front St.
gers_id: a46df713-1d5e-4d3d-883f-d6f88829dab4
status: finished
publishable: true
held_reason: null
lon: -113.99297963333333
lat: 46.86935081666667
eave_height_m: 8.42
total_height_m: 9.41
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000266.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000266.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000266
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Pentagon polygon 36.8m front x 38.9m deep with NE/east notch; model follows extents
    as three sections but east wall is straight (notch not cut) and depth is full polygon depth. Base
    is alley level, so north facade sits on a plinth that does not exist at Front St grade.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/04000266.py
model_file: models/montana/missoula/models-by-gers/a46df713-1d5e-4d3d-883f-d6f88829dab4.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99297963333333
  lat: 46.86935081666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000060000006304f97e8f7f5cc0203e552a4d6f4740dfbd480d927f5cc025c40199426f4740a7a90ab28a7f5cc06e68ca4e3f6f47401f0eb7e8897f5cc0de2ba9c9426f4740b4a5b338887f5cc0fe2b2b4d4a6f47406304f97e8f7f5cc0203e552a4d6f4740
  bbox:
  - -113.9932893
  - 46.8691195
  - -113.9926893
  - 46.8695424
  index_anchor_offset_m: 1.25
---

# 04000266 — Missoula Mercantile Warehouse

221, 229 and 231 E. Front St., Missoula, Missoula County, Montana.

Status **finished**. GERS `a46df713-1d5e-4d3d-883f-d6f88829dab4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000266.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- composed of three commercial storefronts built in succession, from west to east between 1893 and 1912
- Each section of the warehouse is one-story with a full basement
- Front Street is a full story above the alley level at the south side
- six tin capped pilasters that extend from street level to approximately one foot above the parapet
- brick masonry of the north elevation is covered by white stucco, except for the three center-most pilasters, which are highlighted with dark red paint
- wide, four-panel, wood, carriage-style door

## Footprint mismatch

Pentagon polygon 36.8m front x 38.9m deep with NE/east notch; model follows extents as three sections but east wall is straight (notch not cut) and depth is full polygon depth. Base is alley level, so north facade sits on a plinth that does not exist at Front St grade.

## Gaps

- Grade change modeled as 2.4m north plinth with steps on flat base (labeled inference); real street meets storefront level
- Stone west wall is flat light-grey overlay, no ashlar texture (single wall texture is brick)
- Sign lettering omitted by design; recess + bulletin board only
- Section widths split equally; S7 bay counts (2/2/1) govern fenestration

## Judge / review summary

_No judge/review summary recorded in index.yaml._
