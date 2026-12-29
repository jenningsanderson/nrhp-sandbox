---
nrhp_ref: '83001074'
nrhp_refs_all:
- '83001074'
name: Sterling, Fred T., House
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 1310 Gerald Ave.
gers_id: c2ca611e-16f5-4743-9f26-8d090f27f3f3
status: finished
publishable: true
held_reason: null
lon: -113.9952562
lat: 46.8587627
eave_height_m: 6.25
total_height_m: 9.43
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001074
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: Overture/OSM polygon (25.9x19.0m) merges main house with west porch strip,
    north porte-cochere strip and east enclosed-patio range. Model subdivides that polygon by hand; if
    east range is a separate structure the join overstates the house footprint.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/83001074.py
model_file: models/montana/missoula/models-by-gers/c2ca611e-16f5-4743-9f26-8d090f27f3f3.gltf
index: models/montana/missoula/index.yaml
---

# 83001074 — Sterling, Fred T., House

1310 Gerald Ave., Missoula, Missoula County, Montana.

Status **finished**. GERS `c2ca611e-16f5-4743-9f26-8d090f27f3f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83001074.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two story bungalow style home
- rocked faced ashlar masonry foundation
- exterior of the main story is faced with amber-rose brick veneer
- second floor and attic areas are half timbered with beige stucco
- front of the house (west facade) has three pane plate glass windows
- both sides of the large covered porch

## Footprint mismatch

Moderate: Overture/OSM polygon (25.9x19.0m) merges main house with west porch strip, north porte-cochere strip and east enclosed-patio range. Model subdivides that polygon by hand; if east range is a separate structure the join overstates the house footprint.

## Gaps

- Footprint polygon split into main L / west porch / north porte-cochere / east enclosed patio is inferred from text+photos; exact internal divisions not surveyed.
- East enclosed patio/music-room range height and fenestration approximated from p.9; sleeping-porch glazing placement inferred.
- Leaded/stained glass rendered as dark geometry with trim bands, no photo texture; ivy/vegetation in photos omitted.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
