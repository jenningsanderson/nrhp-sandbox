---
nrhp_ref: '98000125'
nrhp_refs_all:
- '98000125'
name: Big Timber Town Hall
state: montana
county: Sweet Grass
county_slug: sweet_grass
city: Big Timber
address: 225 McLeod St.
gers_id: e9aac07f-3c44-462f-8045-1abf1d09c29c
status: finished
publishable: true
held_reason: null
lon: -109.95361338571429
lat: 45.8339545
eave_height_m: 5.0
total_height_m: 12.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000125.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000125.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000125
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon is the merged commercial block (35.5x30.7m bbox), not this
    building alone. Model is the SE 9.14m-wide strip: front SE corner plus 35.05m depth (60ft original
    + 55ft 1955 addition) lands on the polygon''s far NE corner, confirming the strip; NW remainder is
    neighbouring buildings and is left empty. Polygon strip width ~7.9m vs nomination 30ft (9.14m) - text
    width used.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/98000125.py
model_file: models/montana/sweet_grass/models-by-gers/e9aac07f-3c44-462f-8045-1abf1d09c29c.gltf
index: models/montana/sweet_grass/index.yaml
anchor:
  lon: -109.95361338571429
  lat: 45.8339545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000675023e3077d5bc0fc47f0d0c1ea4640835726570c7d5bc058bf3edfbbea46405a547a5c0a7d5bc03651f0b9b8ea46404b15d6d7047d5bc09e31827cbfea46405c9434da057d5bc0d310fa3ec1ea464026361fd7067d5bc074982f2fc0ea4640675023e3077d5bc0fc47f0d0c1ea4640
  bbox:
  - -109.9538782
  - 45.8337624
  - -109.9534206
  - 45.8340398
  index_anchor_offset_m: 5.48
---

# 98000125 — Big Timber Town Hall

225 McLeod St., Big Timber, Sweet Grass County, Montana.

Status **finished**. GERS `e9aac07f-3c44-462f-8045-1abf1d09c29c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000125.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story rectangular building measures 30 by 60 feet
- front elevation is constructed of concrete brick (now painted) while the remaining walls are of locally-quarried, uncoursed sandstone
- front facade is framed by full-height brick piers
- corbeled brick cornice spans between the piers
- open square belfry topped by a hipped roof with flared eaves
- largest and most prominent bay houses the fire hall doors

## Footprint mismatch

MAJOR: Overture polygon is the merged commercial block (35.5x30.7m bbox), not this building alone. Model is the SE 9.14m-wide strip: front SE corner plus 35.05m depth (60ft original + 55ft 1955 addition) lands on the polygon's far NE corner, confirming the strip; NW remainder is neighbouring buildings and is left empty. Polygon strip width ~7.9m vs nomination 30ft (9.14m) - text width used.

## Gaps

- Footprint is merged commercial block; NW remainder (neighbours) left empty, strip width from polygon ~7.9m vs text 30ft=9.14m used
- Facade colour: historic light concrete brick used; 1995 photo shows dark paint
- Side-wall windows inferred (party walls, not described); interior photos pp.7,9,11 not modeled
- Manifest area-default heights 5.0/8.85 rejected; heights by photo proportion

## Judge / review summary

_No judge/review summary recorded in index.yaml._
