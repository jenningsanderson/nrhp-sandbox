---
nrhp_ref: '80002437'
nrhp_refs_all:
- '80002437'
name: Yegen, Peter, House
state: montana
county: Yellowstone
county_slug: yellowstone
city: Billings
address: 209 S. 35th St.
gers_id: 4924d724-4388-4498-9cd6-01cc95fbf83b
status: finished
publishable: true
held_reason: null
lon: -108.51029880000002
lat: 45.77437
eave_height_m: 7.08
total_height_m: 9.59
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002437.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002437.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002437
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'OSM footprint diamond edges 13.4m (front SW) x 14.6m vs nomination 35x50ft (10.7x15.2m):
    depth matches, front width ~2.7m wider than text (porch/steps included or OSM overdraw). Principal
    facade = SW edge (captioned West Elevation, S. 35th St frontage), not longest edge. Rear sunroom/shed
    project beyond footprint.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80002437.py
model_file: models/montana/yellowstone/models-by-gers/4924d724-4388-4498-9cd6-01cc95fbf83b.gltf
index: models/montana/yellowstone/index.yaml
anchor:
  lon: -108.51029880000002
  lat: 45.77437
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000007a354069a8205bc06c5b94d920e3464055f7c8e6aa205bc0f1a1444b1ee34640eb8ec536a9205bc0feb7921d1be34640f88a6ebda6205bc07a71e2ab1de346407a354069a8205bc06c5b94d920e34640
  bbox:
  - -108.510431
  - 45.774265
  - -108.510177
  - 45.77444
  index_anchor_offset_m: 1.98
---

# 80002437 — Yegen, Peter, House

209 S. 35th St., Billings, Yellowstone County, Montana.

Status **finished**. GERS `4924d724-4388-4498-9cd6-01cc95fbf83b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80002437.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The 35 x 50 foot colonial revival house
- two and a half story buff colored brick structure with two bays
- walls are brick with brick expressed as quoins at the corners
- A cast stone band separates the basement from the first floor
- front porch ... using Doric columns
- roof is the original wood shingle with modillions supporting the roof

## Footprint mismatch

OSM footprint diamond edges 13.4m (front SW) x 14.6m vs nomination 35x50ft (10.7x15.2m): depth matches, front width ~2.7m wider than text (porch/steps included or OSM overdraw). Principal facade = SW edge (captioned West Elevation, S. 35th St frontage), not longest edge. Rear sunroom/shed project beyond footprint.

## Gaps

- Front width sculpted to OSM footprint 13.4m vs text 35ft (10.7m); which is correct unresolved
- Side/rear window pattern asymmetrical per text; exact positions regularized from Photos pp.3,5 (trees obscure)
- Rear enclosed sunroom + shed addition from Photo p.5 only, not in S7 text
- Dormer on rear slope not confirmed; only front shed dormer modeled

## Judge / review summary

_No judge/review summary recorded in index.yaml._
