---
nrhp_ref: '96000547'
nrhp_refs_all:
- '96000547'
name: Headquarters Building and Daily Company Annex
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 113--119 W. Front St.
gers_id: 12997ca3-ef53-4205-bf25-2a5b5f2b6c16
status: finished
publishable: true
held_reason: null
lon: -113.99610559999999
lat: 46.870063457142855
eave_height_m: 9.0
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000547.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000547.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000547
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture polygon (33m NE frontage, ~33m deep, SW notch) used as the combined
    square mass per text; annex(west)/Headquarters(east) split at front midpoint is interpretation, not
    a surveyed party line.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/96000547.py
model_file: models/montana/missoula/models-by-gers/12997ca3-ef53-4205-bf25-2a5b5f2b6c16.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -113.99610559999999
  lat: 46.870063457142855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000c2c5e5d3be7f5cc0cc8af216596f474041f6d5b0ba7f5cc08d3a843b616f4740f1b677b2c07f5cc0a222f36d666f47400d37e0f3c37f5cc0db3928bc5f6f4740b58185ddc17f5cc0b2367cc15d6f4740eaf06b7fc27f5cc01eabef575c6f4740c2c5e5d3be7f5cc0cc8af216596f4740
  bbox:
  - -113.996335
  - 46.8699063
  - -113.9957697
  - 46.8703134
  index_anchor_offset_m: 8.58
---

# 96000547 — Headquarters Building and Daily Company Annex

113--119 W. Front St., Missoula, Missoula County, Montana.

Status **finished**. GERS `12997ca3-ef53-4205-bf25-2a5b5f2b6c16`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000547.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- typical two story local commercial building
- single bay storefront with a recessed entrance at center
- Large storefront windows were trimmed with multiple glass block transoms
- Fluted square columns supported a bracketed secondary cornice
- four double-hung windows, each hooded by a triangular pediment
- semicircular pediment at the center of the cornice

## Footprint mismatch

Minor: Overture polygon (33m NE frontage, ~33m deep, SW notch) used as the combined square mass per text; annex(west)/Headquarters(east) split at front midpoint is interpretation, not a surveyed party line.

## Gaps

- Front split annex/Headquarters at footprint midpoint is interpretation; party line not surveyed
- Rear window/loading-door counts approximated from pp.5,7 (rehab-era photos, tarps/scaffolding)
- Stained-glass edging of HQ upper windows not modeled as separate geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
