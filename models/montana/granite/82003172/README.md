---
nrhp_ref: '82003172'
nrhp_refs_all:
- '82003172'
name: Rock Creek Guard Station (24GN165)
state: montana
county: Granite
county_slug: granite
city: Philipsburg
address: W of Philipsburg on Hwy. 348 and the Rock Creek Rd.
gers_id: 5cba2702-7e89-428c-9fae-23d7e7248968
status: finished
publishable: true
held_reason: null
lon: -113.7167526
lat: 46.42229
eave_height_m: 7.63
total_height_m: 6.63
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003172
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Moderate: Overture/OSM rectangle 11.18x10.33m. Depth matches 26ft cabin + 8ft porch
    = 10.36m, but width exceeds the 27ft (8.23m) cabin by ~2.95m. Model is the evidence form (8.23m wide)
    centred in the footprint with porch at the SSW front edge; excess width flagged, not fabricated to
    fit.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003172.py
model_file: models/montana/granite/models-by-gers/5cba2702-7e89-428c-9fae-23d7e7248968.gltf
index: models/montana/granite/index.yaml
---

# 82003172 — Rock Creek Guard Station (24GN165)

W of Philipsburg on Hwy. 348 and the Rock Creek Rd., Philipsburg, Granite County, Montana.

Status **finished**. GERS `5cba2702-7e89-428c-9fae-23d7e7248968`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003172.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one and one-half-story Rock Creek cabin is constructed of logs that were squared by broad axe
- logs are dovetail notched (compound angle) and daubed with cement
- gables have clapboard siding
- cabin measures 27 x 26', with an attached front porch extending 8' beyond the building's southwest wall
- brick chimney vents the original cast iron Majestic
- springhouse built directly over Tindall Creek

## Footprint mismatch

Moderate: Overture/OSM rectangle 11.18x10.33m. Depth matches 26ft cabin + 8ft porch = 10.36m, but width exceeds the 27ft (8.23m) cabin by ~2.95m. Model is the evidence form (8.23m wide) centred in the footprint with porch at the SSW front edge; excess width flagged, not fabricated to fit.

## Gaps

- Springhouse (82ft NE, photo p.5), corral and rail fence not modeled - separate resources.
- Rear door/windows and gable loft windows inferred; only front/gable-end photographed clearly.
- Chimney position inferred near ridge; not visible in p.1. Eave 3.1m/ridge 5.9m/chimney 6.63m by photo proportion + 27x26ft plan; ML/manifest heights rejected.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
