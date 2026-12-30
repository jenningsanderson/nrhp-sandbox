---
nrhp_ref: '86000348'
nrhp_refs_all:
- '86000348'
name: Logan Creek Patrol Cabin
state: montana
county: Flathead
county_slug: flathead
city: West Glacier
address: E side of Going-to-the-Sun Hwy. at Logan Creek crossing
gers_id: 8598a4ec-57a9-41a7-8175-b00e0e54246e
status: finished
publishable: true
held_reason: null
lon: -113.7641075
lat: 48.723848200000006
eave_height_m: 5.0
total_height_m: 4.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000348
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
  footprint_mismatch: 'MAJOR: Overture/OSM footprint is near-square ~9.4x9.0m vs nominated 28x18ft (8.53x5.49m).
    Evidence form modeled centered in footprint, ridge along footprint long axis (NE); footprint width
    is ~3.5m too wide and must not be used as cabin width. Join itself (named Patrol Cabin) appears correct.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/86000348.py
model_file: models/montana/flathead/models-by-gers/8598a4ec-57a9-41a7-8175-b00e0e54246e.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -113.7641075
  lat: 48.723848200000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000965d30b8e6705cc0b61fdf94a85c48403694da8be8705cc0044d9539a75c4840bf3566c8e7705cc035c3fccba45c4840f06316ebe5705cc02e5cb11aa65c4840965d30b8e6705cc0b61fdf94a85c4840
  bbox:
  - -113.7641935
  - 48.7237792
  - -113.7640331
  - 48.7238947
  index_anchor_offset_m: 1.4
---

# 86000348 — Logan Creek Patrol Cabin

E side of Going-to-the-Sun Hwy. at Logan Creek crossing, West Glacier, Flathead County, Montana.

Status **finished**. GERS `8598a4ec-57a9-41a7-8175-b00e0e54246e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000348.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular (28x18') log structure with a corrugated metal-clad gable roof
- logs are saddle notched, with concrete and sapling chinking
- Windows are four-light casements on the east and west walls, barricaded with metal bars and wire
- concrete block exterior chimney on the north (rear) wall, a concrete front stoop, and solid wood door with partial metal sheeting
- structure is painted brown
- unique among patrol cabins in Glacier in its lack of a porch or gable overdoor

## Footprint mismatch

MAJOR: Overture/OSM footprint is near-square ~9.4x9.0m vs nominated 28x18ft (8.53x5.49m). Evidence form modeled centered in footprint, ridge along footprint long axis (NE); footprint width is ~3.5m too wide and must not be used as cabin width. Join itself (named Patrol Cabin) appears correct.

## Gaps

- Interior photos pp.3,5,7 viewed; interior not modeled
- Exact purlin/crown irregularity simplified to regular courses
- Heights by photo/door proportion; manifest area-default 5.0/8.25m rejected

## Judge / review summary

_No judge/review summary recorded in index.yaml._
