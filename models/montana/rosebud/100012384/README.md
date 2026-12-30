---
nrhp_ref: '100012384'
nrhp_refs_all:
- '100012384'
name: Shy Brothers Mercantile
state: montana
county: Rosebud
county_slug: rosebud
city: Ashland
address: 104 Main Street
gers_id: c15669ce-3b4f-4bde-b02b-4c74eeb53f50
status: finished
publishable: true
held_reason: null
lon: -106.26285814
lat: 45.59004784
eave_height_m: 3.8
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012384
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: Overture footprint 8.9x18.9m fits photo massing; SW short edge taken as
    Main St front (street frontage), SE long side is photo side; rear lean-to protrudes beyond footprint
    as photographed.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100012384.py
model_file: models/montana/rosebud/models-by-gers/c15669ce-3b4f-4bde-b02b-4c74eeb53f50.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -106.26285814
  lat: 45.59004784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000182a5a14d1905ac0c03c64ca87cb4640170d198fd2905ac0726bd26d89cb4640f2cea10cd5905ac0cedce80885cb4640bd4b4e92d3905ac087eea36483cb4640182a5a14d1905ac0c03c64ca87cb4640
  bbox:
  - -106.2630035
  - 45.5899473
  - -106.2627612
  - 45.5901315
  index_anchor_offset_m: 2.1
---

# 100012384 — Shy Brothers Mercantile

104 Main Street, Ashland, Rosebud County, Montana.

Status **finished**. GERS `c15669ce-3b4f-4bde-b02b-4c74eeb53f50`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100012384.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Shy Brothers Mercantile ROSEBUD COUNTY, 104 Main Street, Ashland, SG100012384, LISTED, 12/22/2025 (MHS)
- built in 1910, represents the longest-operating business in the community (press summary of nomination)

## Footprint mismatch

Minor: Overture footprint 8.9x18.9m fits photo massing; SW short edge taken as Main St front (street frontage), SE long side is photo side; rear lean-to protrudes beyond footprint as photographed.

## Gaps

- NPS Text/Photos PDFs are 'Unknown Asset' placeholders (not digitized); nomination text not read - sculpted from MHS photo + footprint, labelled
- Heights estimated from two-story photo proportion; Overture ML 3.8m rejected as one-story under-read
- NW side and rear openings inferred (unseen); sign lettering omitted (blank panel)
- Material read from photo as white-painted masonry block/brick; not text-confirmed

## Judge / review summary

_No judge/review summary recorded in index.yaml._
