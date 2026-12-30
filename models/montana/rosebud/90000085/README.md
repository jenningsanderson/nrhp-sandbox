---
nrhp_ref: '90000085'
nrhp_refs_all:
- '90000085'
name: Blue Front Rooming House
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: 1187 Main St.
gers_id: 7b52a396-6a75-4d86-9262-13902c154a00
status: finished
publishable: true
held_reason: null
lon: -106.67577875
lat: 46.26721625
eave_height_m: 3.48
total_height_m: 8.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000085.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000085.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000085
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'MAJOR: Overture polygon named ''Clark Hardware'' merges this building with adjoining
    commercial buildings (23.4x31.1m bbox). Only its SE front edge (7.5m) is the 25ft facade; model is
    the evidence 7.62x12.19m (25x40ft) block extending NW from that edge, remainder of polygon left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000085.py
model_file: models/montana/rosebud/models-by-gers/7b52a396-6a75-4d86-9262-13902c154a00.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.67577875
  lat: 46.26721625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000006000000e0e12cdb3dab5ac08104c58f312247401a33897a41ab5ac08f7fb09d3922474096653ed642ab5ac00155377238224740986e128340ab5ac092697e46332247405d14e2363fab5ac0f3d94b6430224740e0e12cdb3dab5ac08104c58f31224740
  bbox:
  - -106.6759544
  - 46.2671018
  - -106.6756504
  - 46.2673833
  index_anchor_offset_m: 6.84
---

# 90000085 — Blue Front Rooming House

1187 Main St., Forsyth, Rosebud County, Montana.

Status **finished**. GERS `7b52a396-6a75-4d86-9262-13902c154a00`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000085.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story commercial building measuring 25 feet wide by 40 feet deep
- street facade is faced with commercial, light-colored brick, while the remaining walls are red brick
- Side walls have stepped parapets
- bracketed wooden cornice and centered pediment mark the facade; the pediment prominently features the date 1912
- building has a shed roof sloping to the rear
- There is a central chimney of red brick

## Footprint mismatch

MAJOR: Overture polygon named 'Clark Hardware' merges this building with adjoining commercial buildings (23.4x31.1m bbox). Only its SE front edge (7.5m) is the 25ft facade; model is the evidence 7.62x12.19m (25x40ft) block extending NW from that edge, remainder of polygon left empty.

## Gaps

- Footprint merged with adjoining Clark Hardware building; only SE front edge is this building
- ML height 3.48m is the 1-story neighbour, rejected; cornice 7.6m by photo proportion vs 7.62m width
- '1912' rendered as digit blocks, not lettering; bright blue trim paint (name origin) superseded by dark brown per nomination
- West stucco / east party wall blank per text; rear blocked door only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
