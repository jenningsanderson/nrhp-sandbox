---
nrhp_ref: '91000760'
nrhp_refs_all:
- '91000760'
name: Morr, Philip and Ella, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 502 Buck St.
gers_id: 21aa64e9-eb9e-49cb-9765-7c0fb1ea19a0
status: finished
publishable: true
held_reason: null
lon: -114.09481688000001
lat: 46.506551380000005
eave_height_m: 4.66
total_height_m: 6.89
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000760.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000760.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000760
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: 'MAJOR: Overture footprint is a 17.5x8.4 m E-W rectangle; square mass (~8.4 m) +
    west porch + east enclosed porch account for ~12.8 m. Extra ~4.7 m likely merges the contributing
    rear shed/lot depth. Model centered in polygon and not stretched to fill it; true E-W offset unverified.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000760.py
model_file: models/montana/ravalli/models-by-gers/21aa64e9-eb9e-49cb-9765-7c0fb1ea19a0.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09481688000001
  lat: 46.506551380000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000c2c47afe0f865cc0e06014a9d5404740454772f90f865cc0fde31824d8404740430a54b513865cc0df9c5b32d8404740c0875cba13865cc057d92db8d5404740c2c47afe0f865cc0e06014a9d5404740
  bbox:
  - -114.0949541
  - 46.5065204
  - -114.094725
  - 46.5065978
  index_anchor_offset_m: 1.94
---

# 91000760 — Morr, Philip and Ella, House

502 Buck St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `21aa64e9-eb9e-49cb-9765-7c0fb1ea19a0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000760.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-story, wood frame building built in the vernacular pyramidal cottage building tradition
- simple square mass capped by a steep, pyramidal roof
- sided with narrow clapboard simply ornamented with cornerboards and a cornice banding the top
- It has a central brick chimney
- principal (west) facade is symmetrical and faces Buck Avenue
- hipped-roof porch, supported on wooden posts and surrounded by a solid balustrade, extends across the front of the building

## Footprint mismatch

MAJOR: Overture footprint is a 17.5x8.4 m E-W rectangle; square mass (~8.4 m) + west porch + east enclosed porch account for ~12.8 m. Extra ~4.7 m likely merges the contributing rear shed/lot depth. Model centered in polygon and not stretched to fill it; true E-W offset unverified.

## Gaps

- Footprint over-long E-W (see footprintMismatch); house centered in polygon, exact E-W offset within merged polygon unknown
- Heights by photo proportion; Overture ML 4.66 m rejected as neither eave nor peak
- North-elevation window positions irregular per text, exact placement inferred; rear porch side windows inferred
- Contributing rear shed not modeled (separate outbuilding, likely merged into footprint)
- Siding color from B/W photos (light); exact paint color unknown

## Judge / review summary

_No judge/review summary recorded in index.yaml._
