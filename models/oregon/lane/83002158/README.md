---
nrhp_ref: '83002158'
nrhp_refs_all:
- '83002158'
name: Alpha Tau Omega Fraternity House (Old)
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1143 Oak St.
gers_id: 44c94e07-102d-45e5-989c-0e1c4c0e56ba
status: finished
publishable: true
held_reason: null
lon: -123.09086330066981
lat: 44.04723615668782
eave_height_m: 7.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002158.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002158.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002158
  review: pipeline/manual-review/83002158-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 354m2 vs nomination 30x75ft=209m2 and NRHP point 16.7m from footprint;
    likely merges porch/neighbouring volume, rematch/split needed
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 354m2 vs nomination 30x75ft=209m2 and
    NRHP point 16.7m from footprint; likely merges porch/neighbouring volume, rematch/split needed'
sculpt: sculpt.py
source_script: pipeline/manual/83002158.py
model_file: models/oregon/lane/models-by-gers/44c94e07-102d-45e5-989c-0e1c4c0e56ba.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09085308571427
  lat: 44.04727225714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 0103000000010000000e00000058e20165d3c55ec0e92807b309064640197be530cec55ec0a8678bb509064640ae3abc31cec55ec0d669ee320d064640c6ec1b4ecfc55ec0d669ee320d064640c6ec1b4ecfc55ec0768fc7670d064640c6ec1b4ecfc55ec017b5a09c0d064640c6ec1b4ecfc55ec0579ef64a0f064640a258b8f6cfc55ec0579ef64a0f064640d7f84cf6cfc55ec070fa69920e06464006329644d1c55ec0467bbc900e0646407172bf43d1c55ec017b5a09c0d0646403cd22a44d1c55ec041aa17320d064640eda1d865d3c55ec0172b6a300d06464058e20165d3c55ec0e92807b309064640
  bbox:
  - -123.0910277
  - 44.047171
  - -123.0907099
  - 44.0473417
  index_anchor_offset_m: 4.07
---

# 83002158 — Alpha Tau Omega Fraternity House (Old)

1143 Oak St., Eugene, Lane County, Oregon.

Status **finished**. GERS `44c94e07-102d-45e5-989c-0e1c4c0e56ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002158.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 354m2 vs nomination 30x75ft=209m2 and NRHP point 16.7m from footprint; likely merges porch/neighbouring volume, rematch/split needed

## Gaps

- North strip not modelled; point offset labelled

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 354m2 vs nomination 30x75ft=209m2 and NRHP point 16.7m from footprint; likely merges porch/neighbouring volume, rematch/split needed
