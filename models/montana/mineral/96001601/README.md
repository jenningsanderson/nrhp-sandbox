---
nrhp_ref: '96001601'
nrhp_refs_all:
- '96001601'
name: Brinks House
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: 416 Railroad St.
gers_id: dd57ebf7-b01d-4841-9999-9bd5ca88adf7
status: finished
publishable: true
held_reason: null
lon: -114.47911859999999
lat: 47.00362886
eave_height_m: 4.06
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001601
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor-moderate: 8.05x15.87m parallelogram used as outer bounds; depth long relative
    to photo, main/shed/rear split interpreted. Garage east of house is outside footprint and not modeled.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/96001601.py
model_file: models/montana/mineral/models-by-gers/dd57ebf7-b01d-4841-9999-9bd5ca88adf7.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.47911859999999
  lat: 47.00362886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000686b8ebda89e5cc057337c557880474091fb0c5eaa9e5cc02dc83b2c79804740d85f1b96ab9e5cc0f4797bc674804740792f08f6a99e5cc01ee5bbef73804740686b8ebda89e5cc057337c5578804740
  bbox:
  - -114.4792228
  - 47.0035381
  - -114.4790491
  - 47.0036979
  index_anchor_offset_m: 1.78
---

# 96001601 — Brinks House

416 Railroad St., Alberton, Mineral County, Montana.

Status **finished**. GERS `dd57ebf7-b01d-4841-9999-9bd5ca88adf7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001601.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2-story gabled mass with 1-story shed addition along the full width of the east side
- primary entrance is offset under the main gable, a 9-light panelled wooden door and a concrete stoop
- large fixed cottage window is placed adjacent to the front door
- Bevelled clapboard siding clads the residence
- Wooden shingles cover the roof of the main portion
- rolled asphalt roofing on the shed-roofed addition

## Footprint mismatch

Minor-moderate: 8.05x15.87m parallelogram used as outer bounds; depth long relative to photo, main/shed/rear split interpreted. Garage east of house is outside footprint and not modeled.

## Gaps

- Detached contributing garage (2nd contributing building) not modeled - matched building only
- Footprint depth 15.87m is long vs photo foreshortening; main mass modeled 12.5m deep, shed to 15.5m, rear split is interpretation
- West/rear fenestration inferred (no clear photo); no chimney in photos, none modeled
- Heights by photo proportion; Overture ML 4.06m treated as mean not ridge

## Judge / review summary

_No judge/review summary recorded in index.yaml._
