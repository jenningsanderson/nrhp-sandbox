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
lon: -113.99525245263158
lat: 46.85876246842105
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
anchor:
  lon: -113.99525245263158
  lat: 46.85876246842105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000130000009e70c0f8b37f5cc057d17a53ec6d47409d9b36e3b47f5cc057d17a53ec6d474068fba1e3b47f5cc09ab2d30fea6d47403f3a75e5b37f5cc09ab2d30fea6d4740099ae0e5b37f5cc04d49d6e1e86d4740c3c5408db17f5cc0b889ffe0e86d4740f965d58cb17f5cc0ac4bd75dea6d47407703bb50af7f5cc082cc295cea6d4740aca34f50af7f5cc064f5fd8aeb6d47407676e8aaaf7f5cc064f5fd8aeb6d4740ac167daaaf7f5cc06f6f6d97ec6d4740b18bfdc0b07f5cc06f6f6d97ec6d4740b18bfdc0b07f5cc081c0b975ed6d47407b2de8bdb17f5cc081c0b975ed6d47407b2de8bdb17f5cc062bb7b80ee6d4740bce82b48b37f5cc062bb7b80ee6d474087489748b37f5cc045042d6eed6d47409e70c0f8b37f5cc045042d6eed6d47409e70c0f8b37f5cc057d17a53ec6d4740
  bbox:
  - -113.9954156
  - 46.8586694
  - -113.9950753
  - 46.858841
  index_anchor_offset_m: 0.29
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
