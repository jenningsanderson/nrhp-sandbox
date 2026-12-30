---
nrhp_ref: '91000761'
nrhp_refs_all:
- '91000761'
name: Sharp, John, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 306 College St.
gers_id: f55f3b8d-175d-4031-8d31-338f053cf900
status: finished
publishable: true
held_reason: null
lon: -114.0904249142857
lat: 46.50919948571429
eave_height_m: 5.65
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000761.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000761.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000761
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Footprint 21.9x9.6 m: west block fits house+porch, but east arm extending to x=+11.9
    m is far longer than the small east shed addition in the text — likely merged rear/detached structures
    (detached bow-roof shed behind house also contributes, separate). House + small east addition sculpted
    in west/central footprint; east arm left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000761.py
model_file: models/montana/ravalli/models-by-gers/f55f3b8d-175d-4031-8d31-338f053cf900.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.0904249142857
  lat: 46.50919948571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000860c9a4ccb855cc0718b9e002f41474050c82995cb855cc090f238b12c414740b70c384bc9855cc03737a6272c414740a5b84f33c9855cc05a97bfe72c414740dca6d315c7855cc0909614692c4147408e7f55e4c6855cc0e38e37f92d414740860c9a4ccb855cc0718b9e002f414740
  bbox:
  - -114.0905507
  - 46.50916
  - -114.0902644
  - 46.5092469
  index_anchor_offset_m: 1.39
---

# 91000761 — Sharp, John, House

306 College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `f55f3b8d-175d-4031-8d31-338f053cf900`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000761.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- 1\u00bd-story plank-wall house
- simple, vernacular side-gable form with a central brick chimney
- central entrance flanked by large double-hung windows on the primary (south) elevation
- modified hip roof supported by simple chamfered posts with decorative braces projects over the fullwidth porch
- small shedroofed addition, which was likely built very early, projects to the east
- double-hung, 2-over-2 units

## Footprint mismatch

Footprint 21.9x9.6 m: west block fits house+porch, but east arm extending to x=+11.9 m is far longer than the small east shed addition in the text — likely merged rear/detached structures (detached bow-roof shed behind house also contributes, separate). House + small east addition sculpted in west/central footprint; east arm left empty.

## Gaps

- Detached contributing shed behind house not modeled
- Virginia creeper on west/south not modeled as geometry; spoon-carved lintels as plain trim strips
- Weathered terra-cotta/olive paint approximated as muted red-brown; plank vs clapboard distinction not textured separately
- North/rear fenestration inferred; only south+west photo

## Judge / review summary

_No judge/review summary recorded in index.yaml._
