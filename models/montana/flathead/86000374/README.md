---
nrhp_ref: '86000374'
nrhp_refs_all:
- '86000374'
name: Upper Kintla Lake Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: Head of Kintla Lake
gers_id: e0e83911-b82e-4cfd-a75d-4439b9bd5191
status: finished
publishable: true
held_reason: null
lon: -114.24717716
lat: 48.97718288
eave_height_m: 3.0
total_height_m: 4.71
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000374
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'MAJOR: Overture/OSM footprint is 2.5x3.9 m, roughly 57% linear scale of a patrol
    cabin (aspect ratio matches). Model sculpted at evidence size 4.4x7.4 m (cabin+porch) centred on footprint
    centroid, long axis aligned to footprint; front (south) end inferred. Do not use polygon for size.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000374.py
model_file: models/montana/flathead/models-by-gers/e0e83911-b82e-4cfd-a75d-4439b9bd5191.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.24717716
  lat: 48.97718288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000b8358efdd18f5cc02b210ec8147d4840899ae8f3d18f5cc0c675429e137d484053420b64d18f5cc097f1a5a6137d484083ddb06dd18f5cc066dd9acf147d4840b8358efdd18f5cc02b210ec8147d4840
  bbox:
  - -114.2471918
  - 48.9771612
  - -114.2471552
  - 48.9771976
  index_anchor_offset_m: 0.46
---

# 86000374 — Upper Kintla Lake Patrol Cabin

Head of Kintla Lake, West Glacier, Flathead County, Montana.

Status **finished**. GERS `e0e83911-b82e-4cfd-a75d-4439b9bd5191`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000374.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular log cabin with saddle notching, sapling chinking, and square-cut crowns
- rests on a raised concrete alignment foundation, with wire mesh between the ground/foundation and sill logs
- wood-shingled gable roof extends to a porch, with the beam on two posts
- vertical posts beneath five of seven log purlins
- nail-gridded, animalproof entry door faces the lake
- rear and side windows are covered with metal mesh and metal bars

## Footprint mismatch

MAJOR: Overture/OSM footprint is 2.5x3.9 m, roughly 57% linear scale of a patrol cabin (aspect ratio matches). Model sculpted at evidence size 4.4x7.4 m (cabin+porch) centred on footprint centroid, long axis aligned to footprint; front (south) end inferred. Do not use polygon for size.

## Gaps

- Footprint polygon is ~57% linear scale; cabin dimensions are standard-plan inference (no dimensions in nomination), not measured.
- Which end faces the lake is not recorded in sources viewed; front placed at south end of footprint axis.
- Front window right of door inferred (obscured by grass/shadow in photo p.1); side/rear window positions from photo p.3 + text.
- Heights from photo proportion; colors from B&W photos (weathered log/shingle browns).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
