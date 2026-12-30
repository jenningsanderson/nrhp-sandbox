---
nrhp_ref: '91000734'
nrhp_refs_all:
- '91000734'
name: Cook, Calvin and Maggie, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 501 Main St.
gers_id: dc696923-7fac-46c3-bf68-4b9211e4e6b9
status: finished
publishable: true
held_reason: null
lon: -114.0943703857143
lat: 46.506633185714286
eave_height_m: 2.95
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000734
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint 9.2x10.7m NE notch interpreted as open two-story portico excluded from
    OSM polygon: north-bay wall recessed, columns at east footprint line. West single-story section is
    outside footprint and modeled protruding west (evidence form). Canted bay protrudes slightly east
    of footprint edge.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000734.py
model_file: models/montana/ravalli/models-by-gers/dc696923-7fac-46c3-bf68-4b9211e4e6b9.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.0943703857143
  lat: 46.506633185714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000070000002558c1140a865cc0605b9ab6da404740422619390b865cc0666089acda404740950d6b2a0b865cc0d9b11188d740474001e19e4209865cc07aa9d898d7404740723dc04909865cc079a3a025d9404740e99b340d0a865cc03ee7131ed94047402558c1140a865cc0605b9ab6da404740
  bbox:
  - -114.094435
  - 46.5065775
  - -114.0943152
  - 46.5066746
  index_anchor_offset_m: 2.27
---

# 91000734 — Cook, Calvin and Maggie, House

501 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `dc696923-7fac-46c3-bf68-4b9211e4e6b9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000734.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- brick-veneered, two-story, rectangular (28' x 34')
- core structure has a pyramidal hipped roof
- gabled portico protrudes from the east elevation and covers a two-story porch
- principal elevation faces east toward Main Street and is divided into two bays
- turned spindle balustrade connects the columns
- southern bay of the facade is defined by a two-story canted bay

## Footprint mismatch

Footprint 9.2x10.7m NE notch interpreted as open two-story portico excluded from OSM polygon: north-bay wall recessed, columns at east footprint line. West single-story section is outside footprint and modeled protruding west (evidence form). Canted bay protrudes slightly east of footprint edge.

## Gaps

- Contributing stable/garage SW separate, not modeled
- Heights by two-story proportion; Overture ML 2.95 rejected, no NRHP dimensioned height
- Imbricated shingles as plain trim gable; stained-glass balcony door as geometry only
- Canted bay obscured by trees in photo; exact bay angles inferred from text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
