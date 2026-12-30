---
nrhp_ref: '97001590'
nrhp_refs_all:
- '97001590'
name: Summers-Quast Farmstead
state: montana
county: Ravalli
county_slug: ravalli
city: Corvallis
address: 1288 Eastside Hwy.
gers_id: a5df60b6-cd41-4dc2-a5f1-5046ba03adce
status: finished
publishable: true
held_reason: null
lon: -114.11309812857144
lat: 46.3275524
eave_height_m: 5.51
total_height_m: 9.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001590
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: footprint (17.6x15.0m) merges main house, wrap porch and 1952 Florida
    Room, with slanted west edge. Model subdivides by hand inside polygon; porch/main wall line inferred
    from photos, not surveyed.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/97001590.py
model_file: models/montana/ravalli/models-by-gers/a5df60b6-cd41-4dc2-a5f1-5046ba03adce.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.11309812857144
  lat: 46.3275524
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000535e2ba13b875cc08649a764ef294740746db9443f875cc0d3702596ef2947402dbe57633f875cc05e94ea4ceb2947401c171fb03c875cc0c9a60128eb294740d539abaa3c875cc0bd827ef0eb294740c4d155ba3b875cc00449e9e3eb294740535e2ba13b875cc08649a764ef294740
  bbox:
  - -114.1132439
  - 46.3274889
  - -114.1130145
  - 46.3276241
  index_anchor_offset_m: 2.76
---

# 97001590 — Summers-Quast Farmstead

1288 Eastside Hwy., Corvallis, Ravalli County, Montana.

Status **finished**. GERS `a5df60b6-cd41-4dc2-a5f1-5046ba03adce`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97001590.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 2 1/2 story, Colonial Revival style house
- symmetrical with a centered entrance and a three-ranked facade
- rectangular mass with a hipped roof
- full-length front porch wraps around the north and south sides
- Four gabled dormers project from the roof
- pedimented gable ends filled with fishscale shingles

## Footprint mismatch

Moderate: footprint (17.6x15.0m) merges main house, wrap porch and 1952 Florida Room, with slanted west edge. Model subdivides by hand inside polygon; porch/main wall line inferred from photos, not surveyed.

## Gaps

- Contributing outbuildings (cellar, garage, outhouse, barn, greenhouse; Photos pp.9-17) are separate footprints, not in GERS polygon — omitted.
- Height override: Overture ML 5.51m cannot be eave of 2.5 storeys; eave 6.55/ridge 9.15m by photo proportion.
- Main/porch/Florida-Room split inside footprint inferred; fishscale shingles/leaded transoms as trim geometry only.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
