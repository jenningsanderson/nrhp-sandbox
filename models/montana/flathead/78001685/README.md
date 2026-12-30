---
nrhp_ref: '78001685'
nrhp_refs_all:
- '78001685'
name: Belton Chalets
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: U.S. 2
gers_id: c5e2e11e-bdc9-4830-b662-30a2f5491c16
status: finished
publishable: true
held_reason: null
lon: -113.97646156
lat: 48.49682308
eave_height_m: 5.82
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001685.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001685.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001685
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Complex mismatch: nomination is 4 structures (smaller ca.1907 hotel, two 1913 cottages,
    larger 24-room hotel). Matched footprint 35.8x17.9m NE-SW rectangle matches larger hotel size/orientation,
    so only larger hotel modeled; smaller hotel + 2 cottages not in footprint and not modeled. OSM name
    ''Belton Grill'' may point at smaller building - identity uncertainty flagged for coordinator.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001685.py
model_file: models/montana/flathead/models-by-gers/c5e2e11e-bdc9-4830-b662-30a2f5491c16.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.97646156
  lat: 48.49682308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000050dd01437b7e5cc0b1c1c2499a3f4840a11408967e7e5cc07ad0a22d9d3f484052c4d8f8827e5cc0d27c8450943f4840cbec3da67f7e5cc0096ea46c913f484050dd01437b7e5cc0b1c1c2499a3f4840
  bbox:
  - -113.9767439
  - 48.4966255
  - -113.9762733
  - 48.4969842
  index_anchor_offset_m: 4.01
---

# 78001685 — Belton Chalets

U.S. 2, West Glacier, Flathead County, Montana.

Status **finished**. GERS `c5e2e11e-bdc9-4830-b662-30a2f5491c16`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001685.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- group of four structures designed in a style reminescent of the architecture of the Alps
- large 24 room hotel was erected to the south
- All have steep gable roofs and are built of native lumber and stone
- siding is of rough sawn clapboard stained brown
- heavy 6' eaves are supported by 8" square beams
- newer 24-room hotel has large stone columns supporting the main floor porch on the north and west

## Footprint mismatch

Complex mismatch: nomination is 4 structures (smaller ca.1907 hotel, two 1913 cottages, larger 24-room hotel). Matched footprint 35.8x17.9m NE-SW rectangle matches larger hotel size/orientation, so only larger hotel modeled; smaller hotel + 2 cottages not in footprint and not modeled. OSM name 'Belton Grill' may point at smaller building - identity uncertainty flagged for coordinator.

## Gaps

- Only larger hotel modeled; smaller hotel and 2 cottages of complex omitted (not in matched footprint)
- OSM name Belton Grill vs footprint-size identification as larger hotel - verify join
- Overture ML height 5.82m rejected; eave 7.9m/ridge 12.6m (chimney top 13.8m) by photo proportion; slope/site grade not modeled (flat base)
- SE rear elevation unseen - regular casement grid inferred; balcony railing ornament simplified to balusters

## Judge / review summary

_No judge/review summary recorded in index.yaml._
