---
nrhp_ref: '73001053'
nrhp_refs_all:
- '73001053'
name: St. Ignatius Mission
state: montana
county: Lake
county_slug: lake
city: St. Ignatius
address: About 0.1 mi. SE of MT 93 in St. Ignatius
gers_id: 2f0663e1-2feb-45b5-a39f-732701ae6640
status: finished
publishable: true
held_reason: null
lon: -114.1030227
lat: 47.3146447
eave_height_m: 9.25
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001053
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Footprint 42x27m bbox used as outline: west edge 17.7m matches 60ft width and length
    approximates 120ft plus transept/annex notches; tower is inset at west end (no tower protrusion in
    polygon) as in photo. Match was low-confidence/provisional in manifest but name/geometry agree.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/73001053.py
model_file: models/montana/lake/models-by-gers/2f0663e1-2feb-45b5-a39f-732701ae6640.gltf
index: models/montana/lake/index.yaml
---

# 73001053 — St. Ignatius Mission

About 0.1 mi. SE of MT 93 in St. Ignatius, St. Ignatius, Lake County, Montana.

Status **finished**. GERS `2f0663e1-2feb-45b5-a39f-732701ae6640`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001053.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The exterior dimensions are 120 feet by 60 feet
- The belfry is nearly 100 feet high
- present brick church
- exterior brick was obtained and fired in the vicinity of the mission
- present stained glass windows were installed
- View of church. Picture taken from southwest facing northeast (photo caption p.2)

## Footprint mismatch

Footprint 42x27m bbox used as outline: west edge 17.7m matches 60ft width and length approximates 120ft plus transept/annex notches; tower is inset at west end (no tower protrusion in polygon) as in photo. Match was low-confidence/provisional in manifest but name/geometry agree.

## Gaps

- Tower height follows text 'belfry nearly 100 feet' (cupola/cross 29.5m); single distant winter exterior photo alone suggests a lower tower - flagged override
- Only one exterior nomination photo (distant, snow, branches); north/east fenestration mirrored from south
- Transept/annex division at east inferred from footprint notches + photo lower gable; exact plan undocumented in text
- Interior murals/stained glass not modeled beyond window geometry/color
- 1854 log cabin residence and hospital/outbuildings not modeled (separate resources)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
