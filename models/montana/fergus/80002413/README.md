---
nrhp_ref: '80002413'
nrhp_refs_all:
- '80002413'
name: Fergus County Improvement Corporation Dormitory
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 216 7th St., S.
gers_id: cd920c2e-240e-4eb5-a554-ae4440ce8e0f
status: finished
publishable: true
held_reason: null
lon: -109.4292196
lat: 47.0615326
eave_height_m: 3.95
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002413
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002413.py
model_file: models/montana/fergus/models-by-gers/cd920c2e-240e-4eb5-a554-ae4440ce8e0f.gltf
index: models/montana/fergus/index.yaml
---

# 80002413 — Fergus County Improvement Corporation Dormitory

216 7th St., S., Lewistown, Fergus County, Montana.

Status **finished**. GERS `cd920c2e-240e-4eb5-a554-ae4440ce8e0f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002413.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- basically a three story building with the first floor being half in the ground
- 90' x 90' outside with a 30' x 30' light court
- roof is pitched to the exterior of the building and to the light court
- brick is very deep red
- panels of rough painted plaster framed in brick
- twin set of steps to the front entrances are brick

## Gaps

- GERS CORRECTION: manifest GERS a4ea1073-686d-4906-b410-3c8d479a5623 is a provisional 1-floor garages rectangle 37.7x16.7m ~145m SE, incompatible with 90x90ft 3-story text/photos. Model rooted on cd920c2e-240e-4eb5-a554-ae4440ce8e0f, named Calvert Hotel, hotel class, 3 floors, 28.7x27.0m in same Overture cache. Coordinator must merge corrected GERS/lon/lat, not manifest values.
- Heights eave 8.1m/roof 11.8m from drawings + story count; manifest heights belong to wrong footprint. Front orientation (SE edge) inferred from photo p.1 caption looking west + side bay counts.
- Light court modeled as recessed court at roof level with windows; court depth/floor inferred. HOTEL CALVERT sign lettering, flower-box planting and fire-escape detail simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
