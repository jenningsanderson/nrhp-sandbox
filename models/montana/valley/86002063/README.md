---
nrhp_ref: '86002063'
nrhp_refs_all:
- '86002063'
name: Garage and Fire Station
state: montana
county: Valley
county_slug: valley
city: Fort Peck
address: Gasconade St.
gers_id: 0198280f-f2a3-4efb-a95b-89309f06980f
status: finished
publishable: true
held_reason: null
lon: -106.44804415555556
lat: 48.008167444444446
eave_height_m: 4.76
total_height_m: 7.77
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002063
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture polygon bbox 42.2x50.1m, 8 points, is not the L-shaped building
    outline (merged/yard-scale). Sculpted evidence L form (30x9m long wing + 17x9m cross wing) centred
    on footprint centroid, long axis NE-SW per photo captions; do not treat polygon as building footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86002063.py
model_file: models/montana/valley/models-by-gers/0198280f-f2a3-4efb-a95b-89309f06980f.gltf
index: models/montana/valley/index.yaml
anchor:
  lon: -106.44804415555556
  lat: 48.008167444444446
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000009000000a19fa9d7ad9c5ac000efd3a70b01484049bc3c9dab9c5ac086d4a35f110148400c2252d3ae9c5ac031b66b9d130148406f206e98b29c5ac05aca43f0090148402bd43f2dab9c5ac0571fb4c3040148405c02f04fa99c5ac0543b1e8e09014840a999ffa1aa9c5ac0b385d6790a01484037b00bf5aa9c5ac00770c4a409014840a19fa9d7ad9c5ac000efd3a70b014840
  bbox:
  - -106.4484006
  - 48.0079579
  - -106.447834
  - 48.0084111
  index_anchor_offset_m: 13.36
---

# 86002063 — Garage and Fire Station

Gasconade St., Fort Peck, Valley County, Montana.

Status **finished**. GERS `0198280f-f2a3-4efb-a95b-89309f06980f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- constructed in the Swiss Chalet style and is a one-story building
- L shaped plan with a gable roof
- wood frame structure with wood horizontal siding, and a composition roof
- Originally, all the Swiss Chalet buildings at Fort Peck were stained either brown or gray
- There is some minor timber bracketing on the structure

## Footprint mismatch

MAJOR: Overture polygon bbox 42.2x50.1m, 8 points, is not the L-shaped building outline (merged/yard-scale). Sculpted evidence L form (30x9m long wing + 17x9m cross wing) centred on footprint centroid, long axis NE-SW per photo captions; do not treat polygon as building footprint.

## Gaps

- Footprint merged/yard-scale (42x50m); wing dimensions estimated from vehicle-door scale in photos, not surveyed
- Orientation/position within footprint inferred from photo captions (looking NW/NE); principal facades SE
- Rear/NW fenestration inferred; trim colour not determinable from B/W photos
- Sign board modelled blank (no lettering)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
