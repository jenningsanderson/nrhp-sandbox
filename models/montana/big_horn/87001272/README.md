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
lon: -107.3618278
lat: 45.31415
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
