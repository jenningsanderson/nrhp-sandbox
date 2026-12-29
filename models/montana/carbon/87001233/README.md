---
nrhp_ref: '87001233'
nrhp_refs_all:
- '87001233'
name: Forsman House
state: montana
county: Carbon
county_slug: carbon
city: Bridger
address: 406 E. Carbon Ave.
gers_id: 417e47f0-b142-48be-a3fb-ea43bbb9c791
status: finished
publishable: true
held_reason: null
lon: -108.9086665
lat: 45.2931771
eave_height_m: 4.47
total_height_m: 8.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001233.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001233.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001233
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001233.py
model_file: models/montana/carbon/models-by-gers/417e47f0-b142-48be-a3fb-ea43bbb9c791.gltf
index: models/montana/carbon/index.yaml
---

# 87001233 — Forsman House

406 E. Carbon Ave., Bridger, Carbon County, Montana.

Status **finished**. GERS `417e47f0-b142-48be-a3fb-ea43bbb9c791`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001233.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1 1/2 story gambrel roofed house features walls of coursed sandstone block on the first floor with wood frame construction on the second, decorated with diamond-cut shingles in the gambrel ends of the large dormers
- native sandstone walls, porch apron/ and supports are of rock-faced blocks set with rounded, raised, tooled mortar joints
- porch, which spans the front (north) facade, apparently also supported a balcony above, as evidenced by the second story door on this facade
- rear porch was enclosed with vertical siding and small casement windows, circa 1948
- two story hipped roofed, square bay protrudes from the west facade
- band of three one-over-one double hung windows with narrow one-over-one sidelifts were used in this bay on both floors

## Gaps

- Footprint is Microsoft ML only (no OSM source); main block ~1270sf + south enclosed porch ~414sf matches text areas, west bay protrusion matches text -- join corroborated but ML outline approximate.
- Front porch built proud north of footprint; porch detail obscured by cars/trees in p.1, balcony removed by 1987 (upper door only).
- West dormer inferred symmetric to east (text: large dormers plural); diamond-cut shingles represented by trim material, not pattern geometry.
- Eave 3.25m/ridge 7.9m photo ratio; Overture ML 4.47m is mid-gambrel.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
