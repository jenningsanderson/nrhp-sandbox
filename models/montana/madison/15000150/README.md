---
nrhp_ref: '15000150'
nrhp_refs_all:
- '15000150'
name: Doncaster Round Barn
state: montana
county: Madison
county_slug: madison
city: Twin Bridges
address: Riverside Dr.
gers_id: becc98d9-4833-446c-b2ee-eca12b0113e0
status: finished
publishable: true
held_reason: null
lon: -112.3137758
lat: 45.570113
eave_height_m: 5.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000150
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: Overture ML footprint is a 23.8x27.6m rectangle vs nominated 29.1m-diameter circle;
    evidence circle centred on footprint centroid, east vestibule toward Riverside Dr. Model overhangs
    rectangle at cardinal points.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/15000150.py
model_file: models/montana/madison/models-by-gers/becc98d9-4833-446c-b2ee-eca12b0113e0.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -112.3137758
  lat: 45.570113
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000e811a3e716145cc0ff942a51f6c846408cbfed0912145cc0ed293927f6c8464062122ee411145cc054a86e2efec84640a72215c616145cc066136058fec84640e811a3e716145cc0ff942a51f6c84640
  bbox:
  - -112.313898
  - 45.570012
  - -112.313592
  - 45.570262
  index_anchor_offset_m: 3.57
---

# 15000150 — Doncaster Round Barn

Riverside Dr., Twin Bridges, Madison County, Montana.

Status **finished**. GERS `becc98d9-4833-446c-b2ee-eca12b0113e0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000150.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- three-story round wood frame barn
- measures approximately 95.5 feet in diameter on the ground level, 73.8 feet on the second level, and 29.6 feet on the third
- conical upper level roof
- second story multi-shed roof
- gable roof vestibules facing east and west
- Four windows occur on the top level, eight on the second level, and 20 windows and 20 doors on the ground level

## Footprint mismatch

Overture ML footprint is a 23.8x27.6m rectangle vs nominated 29.1m-diameter circle; evidence circle centred on footprint centroid, east vestibule toward Riverside Dr. Model overhangs rectangle at cardinal points.

## Gaps

- Photos PDF not digitized (placeholder); used Text-PDF embedded photos pp.52-61
- Tier heights photo-proportioned (ground eave 3.6m, total 14.6m incl. windmill base); manifest area-default 5.0m rejected for 3 storeys
- Scroll-sawn lintels/modillions approximated as white trim; diagonal stickwork/X-bracing simplified
- Third-tier diameter follows text 29.6ft though photos suggest slightly larger

## Judge / review summary

_No judge/review summary recorded in index.yaml._
