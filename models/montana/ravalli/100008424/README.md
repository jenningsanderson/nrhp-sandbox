---
nrhp_ref: '100008424'
nrhp_refs_all:
- '100008424'
name: Como School
state: montana
county: Ravalli
county_slug: ravalli
city: Darby
address: Jct. of Old Darby Rd. and US 93
gers_id: 0236ca5d-649b-4900-a9f3-667070ee7a83
status: finished
publishable: true
held_reason: null
lon: -114.17605466
lat: 46.0906635
eave_height_m: 3.23
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008424.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008424.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008424
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor: ML rectangle 12.4x8.7m does not show cloakroom inset; model insets east
    cloakroom to 6.0m wide per photo, main block fills footprint width.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100008424.py
model_file: models/montana/ravalli/models-by-gers/0236ca5d-649b-4900-a9f3-667070ee7a83.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.17605466
  lat: 46.0906635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000f4eed984458b5cc07c80eecb990b4740badffce1428b5cc046f762de990b4740ea7aa2eb428b5cc027ecec759c0b4740248a7f8e458b5cc0c8b5a1629c0b4740f4eed984458b5cc07c80eecb990b4740
  bbox:
  - -114.1761204
  - 46.090631
  - -114.1759572
  - 46.0907123
  index_anchor_offset_m: 1.52
---

# 100008424 — Como School

Jct. of Old Darby Rd. and US 93, Darby, Ravalli County, Montana.

Status **finished**. GERS `0236ca5d-649b-4900-a9f3-667070ee7a83`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008424.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Carpenters added a gabled cloakroom with a bell tower to the front of the school in 1910-11
- A single band of windows on the north wall avoided cross lighting
- Looking northwest at the south (side) and east (front) walls of the Como Schoolhouse
- construction of a new Como School in 1902

## Footprint mismatch

Minor: ML rectangle 12.4x8.7m does not show cloakroom inset; model insets east cloakroom to 6.0m wide per photo, main block fills footprint width.

## Gaps

- NPS Text/Photos PDFs return Unknown Asset PNG (not digitized); evidence is Historic Montana sign text + nomination-sourced photos, not the full nomination S7
- Heights estimated from photo proportion; Overture ML height 3.23m rejected as below eave
- South-wall small window and cloakroom side windows partly inferred; teacherage/outhouses not modeled (not in footprint)
- Bell tower cap pyramidal approximation of gabled cap in photo

## Judge / review summary

_No judge/review summary recorded in index.yaml._
