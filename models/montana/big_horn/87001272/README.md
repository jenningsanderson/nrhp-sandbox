---
nrhp_ref: '87001272'
nrhp_refs_all:
- '87001272'
name: Chivers Memorial Church
state: montana
county: Big Horn
county_slug: big_horn
city: Lodge Grass
address: E of Chicago Burlington RR tracks, W side of US 87
gers_id: 57d59d66-d31d-4a03-9db7-dfd9509ba3df
status: finished
publishable: true
held_reason: null
lon: -107.36177746153847
lat: 45.31416438461539
eave_height_m: 4.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001272.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001272.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001272
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: OSM footprint is a diagonal 40.9x37.8m complex polygon; model uses axis-aligned
    church/lodge/parsonage/Sunday-school volumes approximating its extent and the text layout (church
    NE, lodge centre, parsonage south, Sunday school east rear). Diagonal edges and exact wing junctions
    are not followed; Sunday-school and lodge extents are interpretation.
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/87001272.py
model_file: models/montana/big_horn/models-by-gers/57d59d66-d31d-4a03-9db7-dfd9509ba3df.gltf
index: models/montana/big_horn/index.yaml
anchor:
  lon: -107.36177746153847
  lat: 45.31416438461539
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d00000088bebb9525d75ac035d252793ba84640361d01dc2cd75ac0ad6a494739a84640ba15c26a2cd75ac06de34f5436a84640fd6ce4ba29d75ac0c6fa062637a84640d9b0a6b228d75ac0db696b4430a8464046b5882826d75ac094895b0531a84640f240649126d75ac021ae9cbd33a84640cae1934e24d75ac039d6c56d34a8464005fa449e24d75ac0de567a6d36a84640d427b9c326d75ac0672618ce35a8464081b3942c27d75ac0f54a598638a846407c2aa73d25d75ac0cb83f41439a8464088bebb9525d75ac035d252793ba84640
  bbox:
  - -107.362113
  - 45.313973
  - -107.361591
  - 45.314315
  index_anchor_offset_m: 4.25
---

# 87001272 — Chivers Memorial Church

E of Chicago Burlington RR tracks, W side of US 87, Lodge Grass, Big Horn County, Montana.

Status **finished**. GERS `57d59d66-d31d-4a03-9db7-dfd9509ba3df`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001272.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- gable-ended, wood frame church building with a central bell tower over the entryvestibule, a council lodge hall, Sunday-school room, and parsonage - all under one roof
- The building is oriented toward the west, and the church portion projects from the main body of the building
- The roof is an intersecting gable, with the church on the northeast, the council lodge in the center, the parsonage at the south, and the Sunday school room projecting from the east (rear) elevation
- The entire building is sheathed with beveled siding with metal corner coverings
- A small water table encircles the building above the concrete foundation
- Windows in the parsonage are 6/6 wooden, double hung units and those of the council lodge are 9/9

## Footprint mismatch

OSM footprint is a diagonal 40.9x37.8m complex polygon; model uses axis-aligned church/lodge/parsonage/Sunday-school volumes approximating its extent and the text layout (church NE, lodge centre, parsonage south, Sunday school east rear). Diagonal edges and exact wing junctions are not followed; Sunday-school and lodge extents are interpretation.

## Gaps

- Axis-aligned massing inside diagonal complex footprint; exact wing plan/junctions inferred
- Only one nomination photo (looking northeast); north/east elevations inferred
- Tower described as central over vestibule; photo reads at west/entry end of church block — modeled there
- Stained-glass colour/transom lettering not modeled (accent glazing only)
- Parsonage/lodge boundary within combined block inferred

## Judge / review summary

_No judge/review summary recorded in index.yaml._
