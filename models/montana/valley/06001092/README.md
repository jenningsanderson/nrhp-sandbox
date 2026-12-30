---
nrhp_ref: 06001092
nrhp_refs_all:
- 06001092
name: Rundle Building
state: montana
county: Valley
county_slug: valley
city: Glasgow
address: 208 Fifth St. S
gers_id: 13753afb-59fe-40a0-aa4f-79f8a882bdc7
status: finished
publishable: true
held_reason: null
lon: -106.63731775384615
lat: 48.19384949999999
eave_height_m: 10.11
total_height_m: 11.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001092
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: high
  provisional: false
  footprint_mismatch: 'Minor: footprint polygon (36.9m east edge, 24.1m north edge, chamfered NE corner,
    SW cul-de-sac notch) used as-is; slightly under announced 90x130ft (27.4x39.6m).'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06001092.py
model_file: models/montana/valley/models-by-gers/13753afb-59fe-40a0-aa4f-79f8a882bdc7.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.63731775384615
  lat: 48.19384949999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000d000000fff27ffdc6a85ac0baff7ee7cd184840dd39de2ec5a85ac04dadad8ed21848405afc016ac5a85ac0d5a425a0d31848401c5cdf2ccaa85ac0f74086e9d61848400f7adbf1cba85ac0d606825bd218484069f68ab8caa85ac0d6f21483d1184840aafc21eccaa85ac065f5b3fdd018484038279b17cca85ac000cee6ccd11848406732d241cda85ac0070d58cdce184840a450bb04cca85ac049ba66f2cd184840af9c18edcca85ac0c2244b9ccb184840e118b8f2c8a85ac0f8437ddcc8184840fff27ffdc6a85ac0baff7ee7cd184840
  bbox:
  - -106.6375279
  - 48.1936298
  - -106.6370351
  - 48.1940586
  index_anchor_offset_m: 1.42
---

# 06001092 — Rundle Building

208 Fifth St. S, Glasgow, Valley County, Montana.

Status **finished**. GERS `13753afb-59fe-40a0-aa4f-79f8a882bdc7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001092.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, brick, three-story Western Commercial building
- colorful detailed terra cotta tile work, raised brick arches, and coped, shaped parapet walls
- northeast corner features an angled entry
- forty-five degree bay at the entry, like the end bays of the facades, extend slightly beyond the plane of the wall, and each terminate in a high, shaped parapet
- ten window openings on each floor of the second and third story levels of the north elevation
- 15 window openings on each of the second and third floor levels on the east elevation

## Footprint mismatch

Minor: footprint polygon (36.9m east edge, 24.1m north edge, chamfered NE corner, SW cul-de-sac notch) used as-is; slightly under announced 90x130ft (27.4x39.6m).

## Gaps

- South upper windows modeled 7 on alley edge + west/notch windows vs text 9 across south elevation (photo p.3 shows fewer)
- Painted Glasgow Courier sign represented as blank sign field, no lettering
- Terra cotta tile color (teal accent) inferred; B&W photos
- Interior pressed-tin ceiling (photo p.5) not modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
