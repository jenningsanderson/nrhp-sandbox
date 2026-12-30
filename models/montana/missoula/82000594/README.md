---
nrhp_ref: '82000594'
nrhp_refs_all:
- '82000594'
name: Palace Hotel
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 147 W. Broadway
gers_id: 4211ad1c-7f83-489f-9f9e-b543e9554337
status: finished
publishable: true
held_reason: null
lon: -113.99542910000001
lat: 46.87219365714286
eave_height_m: 5.0
total_height_m: 18.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000594.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000594.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000594
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82000594.py
model_file: models/montana/missoula/models-by-gers/4211ad1c-7f83-489f-9f9e-b543e9554337.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99542910000001
  lat: 46.87219365714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000700000081012956b27f5cc015fa0560a86f4740918ebcbdb57f5cc085f12e72aa6f4740187d6022b97f5cc0ea7f14d09f6f474061bfcc1cb77f5cc0f619619b9e6f4740387469b2b57f5cc0f705f4c29d6f4740c837256ab37f5cc023b42feaa46f474081012956b27f5cc015fa0560a86f4740
  bbox:
  - -113.9956747
  - 46.872002
  - -113.9952598
  - 46.8723891
  index_anchor_offset_m: 7.83
---

# 82000594 — Palace Hotel

147 W. Broadway, Missoula, Missoula County, Montana.

Status **finished**. GERS `4211ad1c-7f83-489f-9f9e-b543e9554337`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82000594.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- composite building with the original structure being erected in 1909 and a later addition of equal magnitude being erected in 1941
- original building is a five story masonry structure
- vernacular commercial style with a subtle Egyptian flare
- three bay format with the central bay being the accenting bay rising above the equal side bays
- window pattern which falls within the bays in a three-two-three symmetrical pattern
- base is distinguished by its grand scale (approximately 14') and use of glass and rusticated stone

## Gaps

- Height mismatch flagged: manifest eave 5.0m is area-default, impossible for 5/6 stories; heights inferred (original 17.4m, annex 18.6m), no Overture height.
- Footprint is a single 39.2x17.6m rectangle; original/annex split at mid-length inferred from 'equal magnitude, side-by-side' + photo; lightwells are interior/roof only (dark roof wells), not cut through massing.
- Polychrome brick (red piers/salmon panels/ox-blood trim) collapsed to one wall + trim; thunderbird and PALACE sign lettering as plain panels/frame, no photo textures. SE/SW elevations inferred.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
