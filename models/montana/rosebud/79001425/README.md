---
nrhp_ref: '79001425'
nrhp_refs_all:
- '79001425'
name: Rosebud County Deaconess Hospital
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: N. 17th Ave
gers_id: 00c2083f-d51f-412c-bda6-d8fb7ee00bfa
status: finished
publishable: true
held_reason: null
lon: -106.6701822
lat: 46.271336
eave_height_m: 6.5
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001425.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001425.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001425
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture footprint is the merged modern hospital complex (74x76 m, 2,053
    m2, three wings on rotated Forsyth grid), not the 1921 block. Historic ~27x13 m block sculpted at
    evidence size (2nd floor 4,000 sq ft) aligned NW-SE, front SW, solarium SE, centred on footprint centroid;
    which modern wing, if any, is the 1921 block is unverified from the nomination alone.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/79001425.py
model_file: models/montana/rosebud/models-by-gers/00c2083f-d51f-412c-bda6-d8fb7ee00bfa.gltf
index: models/montana/rosebud/index.yaml
---

# 79001425 — Rosebud County Deaconess Hospital

N. 17th Ave, Forsyth, Rosebud County, Montana.

Status **finished**. GERS `00c2083f-d51f-412c-bda6-d8fb7ee00bfa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001425.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The two story structure, with a daylight basement
- classical entrance and finely detailed wood pediment
- solarium with exposure to the east, south and west
- Stone medallions are inset into the masonry between the main floor and second floor windows
- wood shingled hip roof
- red brick with raked joints layed in an English bond

## Footprint mismatch

MAJOR: Overture footprint is the merged modern hospital complex (74x76 m, 2,053 m2, three wings on rotated Forsyth grid), not the 1921 block. Historic ~27x13 m block sculpted at evidence size (2nd floor 4,000 sq ft) aligned NW-SE, front SW, solarium SE, centred on footprint centroid; which modern wing, if any, is the 1921 block is unverified from the nomination alone.

## Gaps

- Wing identity/position within merged complex unverified; model centred, not placed on a specific modern wing
- Aluminum fire exit on south elevation and east ramp nosing described but not modeled in detail
- Window sash pattern inferred (double-hung); AC units/storm windows in photos omitted
- Heights by photo proportion; no dimensioned height in text; chimneys 12.2 m above ridge

## Judge / review summary

_No judge/review summary recorded in index.yaml._
