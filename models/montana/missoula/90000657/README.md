---
nrhp_ref: '90000657'
nrhp_refs_all:
- '90000657'
name: Model Laundry and Apartments
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 131 W. Alder St.
gers_id: 5f6333bc-6954-41cc-b0b6-948d376a9793
status: finished
publishable: true
held_reason: null
lon: -113.9937041
lat: 46.8751494
eave_height_m: 5.0
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000657.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000657.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000657
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor/provisional join: manifest confidence low, provisional true, but Overture
    name ''The Dorothy'' matches Dorothy Apartments and 9.0x34 m polygon matches narrow 3-bay front/deep
    plan; used as-is. Rear stucco porch/chimney project beyond footprint as described/photographed.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000657.py
model_file: models/montana/missoula/models-by-gers/5f6333bc-6954-41cc-b0b6-948d376a9793.gltf
index: models/montana/missoula/index.yaml
---

# 90000657 — Model Laundry and Apartments

131 W. Alder St., Missoula, Missoula County, Montana.

Status **finished**. GERS `5f6333bc-6954-41cc-b0b6-948d376a9793`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000657.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, two-story, stretcher bond brick commercial building with a flat roof and wooden cornice
- overhanging wooden cornice with brick dentilation under the eaves
- horizontal brick frieze consists of inset ornamentation over two raised stretcher belt courses
- one-over-one units with a continuous, rusticated sandstone sill
- four, wood frame, double-hung, eight-over-one windows
- canopy is wood frame (1x10) with a molded metal cornice

## Footprint mismatch

Minor/provisional join: manifest confidence low, provisional true, but Overture name 'The Dorothy' matches Dorothy Apartments and 9.0x34 m polygon matches narrow 3-bay front/deep plan; used as-is. Rear stucco porch/chimney project beyond footprint as described/photographed.

## Gaps

- Heights estimated by photo proportion; Overture area-default 5.0 m rejected for two stories + cornice. Chimney 11.6 m (three-story per text).
- Text places entry west / 4-window bay east and detailed side west; modelled so, though p.1 side sliver/street corner orientation is ambiguous at this scale.
- West-side window count/positions and east party-wall windows are regularised from text + p.3; not every opening is individually photographed.
- Basement window wells/glass blocks hinted only; below-grade detail not modelled.
- Rear porch Z-stair is a stepped hint inside the stucco enclosure, not a surveyed stair.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
