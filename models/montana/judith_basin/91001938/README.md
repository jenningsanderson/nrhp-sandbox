---
nrhp_ref: '91001938'
nrhp_refs_all:
- '91001938'
name: Meadowbrook Stock Farm
state: montana
county: Judith Basin
county_slug: judith_basin
city: Hobson
address: US 87
gers_id: 25202282-837c-4618-8901-d6e10ed407d7
status: finished
publishable: true
held_reason: null
lon: -109.849782
lat: 47.02635728571429
eave_height_m: 5.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001938
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: GERS/ML footprint (12.3x29.8m N-S + south-west extension) is the Big Horse
    Barn with south lean-to, NOT the cast-stone main residence described in manifest synthesis. Model
    sculpts the barn at its footprint; residence/other contributing buildings flagged, not modeled.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91001938.py
model_file: models/montana/judith_basin/models-by-gers/25202282-837c-4618-8901-d6e10ed407d7.gltf
index: models/montana/judith_basin/index.yaml
anchor:
  lon: -109.849782
  lat: 47.02635728571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000338d261763765bc07e5704ff5b8347401b4b581b63765bc023d8b8fe5d83474057b1f84d61765bc0f4531c075e834740f8a8bf5e61765bc0b4e908e06683474044de72f563765bc0e36da5d766834740bb287ae063765bc07e5704ff5b834740338d261763765bc07e5704ff5b834740
  bbox:
  - -109.849851
  - 47.026245
  - -109.849689
  - 47.026577
  index_anchor_offset_m: 9.35
---

# 91001938 — Meadowbrook Stock Farm

US 87, Hobson, Judith Basin County, Montana.

Status **finished**. GERS `25202282-837c-4618-8901-d6e10ed407d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001938.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Presently, there are 10 buildings and 5 structures on the Meadowbrook Stock Farm, all of which contribute
- main residence is a two-story farmhouse built in 1908 of cast stone
- Big Horse Barn: three-story, gambrel-roofed, wooden barn
- roof is formed in a continuous arch with bracing at each angle
- narrow, weatherboard siding and a wood shingle roof
- Large, sliding, cross-reinforced doors are located at the main, rear, and side entrances

## Footprint mismatch

MAJOR: GERS/ML footprint (12.3x29.8m N-S + south-west extension) is the Big Horse Barn with south lean-to, NOT the cast-stone main residence described in manifest synthesis. Model sculpts the barn at its footprint; residence/other contributing buildings flagged, not modeled.

## Gaps

- MAJOR: matched footprint is Big Horse Barn, not main residence - residence and 9 other contributing buildings + 5 structures not modeled
- Heights by photo proportion vs 12.3m footprint width; no Overture height
- Ventilator inset-panel lettering omitted; gambrel is 2-stage, not continuous arch
- South lean-to form from footprint extension + text; not clearly visible in barn photos pp.21,23

## Judge / review summary

_No judge/review summary recorded in index.yaml._
