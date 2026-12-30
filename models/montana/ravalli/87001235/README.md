---
nrhp_ref: '87001235'
nrhp_refs_all:
- '87001235'
name: Riverside
state: montana
county: Ravalli
county_slug: ravalli
city: Hamilton
address: Eastside Hwy.
gers_id: 99ae763b-eee3-4b84-9b6e-9d4e45e90f7a
status: finished
publishable: true
held_reason: null
lon: -114.14132692000001
lat: 46.26608462
eave_height_m: 5.0
total_height_m: 13.03
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001235.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001235.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001235
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is an 11.0x8.0m small building (likely an estate outbuilding),
    not the 29.6x14.3m (97x47ft) main rectangle — wrong join. Model sculpted at nomination dimensions,
    east facade +x, centered on footprint centroid; position/orientation on the estate is unverified and
    needs re-join to the mansion footprint.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001235.py
model_file: models/montana/ravalli/models-by-gers/99ae763b-eee3-4b84-9b6e-9d4e45e90f7a.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.14132692000001
  lat: 46.26608462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000007d586fd40a895cc07675221c0e22474066a3737e0a895cc08db1b8a40f2247405f2283810c895cc0f8054f7c1022474076d77ed70c895cc075898ff40e2247407d586fd40a895cc07675221c0e224740
  bbox:
  - -114.1414088
  - 46.2660556
  - -114.1412655
  - 46.2661281
  index_anchor_offset_m: 1.12
---

# 87001235 — Riverside

Eastside Hwy., Hamilton, Ravalli County, Montana.

Status **finished**. GERS `99ae763b-eee3-4b84-9b6e-9d4e45e90f7a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001235.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two and one-half stories with an L-shaped plan
- main rectangle measures 97' X 47' with a 42' X 49' wing to the west
- verandas extend the house to 122' X 68'
- one-story, mansard-roofed addition to the south dates to 1913
- constructed of buff-colored Hebron (North Dakota) brick
- roof is hipped and covered with slate-simulated, asbestos shingles

## Footprint mismatch

MAJOR: Overture footprint is an 11.0x8.0m small building (likely an estate outbuilding), not the 29.6x14.3m (97x47ft) main rectangle — wrong join. Model sculpted at nomination dimensions, east facade +x, centered on footprint centroid; position/orientation on the estate is unverified and needs re-join to the mansion footprint.

## Gaps

- MAJOR footprint mismatch (see footprintMismatch): mansion centered on wrong-join centroid, true estate position/orientation unverified
- West wing exact plan/ell geometry interpreted from text dimensions; west/south elevations irregular per text, fenestration partly inferred
- Roof-deck balustrade (in storage at nomination) not modeled
- Heights from photo proportion; Overture height absent
- Interiors/grounds/outbuildings (Photos pp.15-44) not modeled; playhouse/laundry/greenhouse excluded

## Judge / review summary

_No judge/review summary recorded in index.yaml._
