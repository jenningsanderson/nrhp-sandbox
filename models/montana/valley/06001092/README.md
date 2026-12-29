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
lon: -106.6373001
lat: 48.1938445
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
