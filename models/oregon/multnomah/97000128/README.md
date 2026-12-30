---
nrhp_ref: '97000128'
nrhp_refs_all:
- '97000128'
name: Olympic Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 707 N.W. 19th St.
gers_id: cf7ba33c-19fd-4df8-9d6c-1acae56eaf44
status: finished
publishable: true
held_reason: null
lon: -122.69068355555555
lat: 45.52802495555555
eave_height_m: 10.8
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000128
  review: pipeline/manual-review/97000128-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000128.py
model_file: models/oregon/multnomah/models-by-gers/cf7ba33c-19fd-4df8-9d6c-1acae56eaf44.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69068355555555
  lat: 45.52802495555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000028b9c32632ac5ec0c3a27d079ac3464019b1aab937ac5ec040f273e899c34640075dc2a137ac5ec0b5cb6db191c3464063473e0a32ac5ec0cd3b4ed191c346405d424f1432ac5ec007488f3a95c34640a3cb9bc335ac5ec07e92962595c34640c12962c735ac5ec01e28017b96c346402ebeb21c32ac5ec0a7ddf98f96c3464028b9c32632ac5ec0c3a27d079ac34640
  bbox:
  - -122.6909012
  - 45.5278837
  - -122.6905542
  - 45.5281381
  index_anchor_offset_m: 12.32
---

# 97000128 — Olympic Apartment Building

707 N.W. 19th St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cf7ba33c-19fd-4df8-9d6c-1acae56eaf44`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000128.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
