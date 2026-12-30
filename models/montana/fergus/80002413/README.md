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
gers_id: a4ea1073-686d-4906-b410-3c8d479a5623
status: finished
publishable: true
held_reason: null
lon: -109.4279616
lat: 47.060517600000004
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
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002413.py
model_file: models/montana/fergus/models-by-gers/a4ea1073-686d-4906-b410-3c8d479a5623.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.4279616
  lat: 47.060517600000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000f04fa912655b5bc08faa2688ba87474058ffe7305f5b5bc0a3cedc43c28747401b7fa2b2615b5bc0890ad5cdc5874740b3cf6394675b5bc075e61e12be874740f04fa912655b5bc08faa2688ba874740
  bbox:
  - -109.428197
  - 47.06038
  - -109.427685
  - 47.060724
  index_anchor_offset_m: 4.11
---

# 80002413 — Fergus County Improvement Corporation Dormitory

216 7th St., S., Lewistown, Fergus County, Montana.

Status **finished**. GERS `a4ea1073-686d-4906-b410-3c8d479a5623`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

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
