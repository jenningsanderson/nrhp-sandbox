---
nrhp_ref: 04001381
nrhp_refs_all:
- 04001381
name: Howard School
state: montana
county: Rosebud
county_slug: rosebud
city: Forsyth
address: Old MT 10
gers_id: ef0ab277-4a07-4ad5-b402-9126313a9121
status: finished
publishable: true
held_reason: null
lon: -106.8990102
lat: 46.2699156
eave_height_m: 6.4
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001381.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001381.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001381
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: footprint rectangle 10.36x16.85m recovered from the long edges fits the
    school including the south porch notch in the polygon; well house/outhouses outside footprint not
    modeled.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/04001381.py
model_file: models/montana/rosebud/models-by-gers/ef0ab277-4a07-4ad5-b402-9126313a9121.gltf
index: models/montana/rosebud/index.yaml
---

# 04001381 — Howard School

Old MT 10, Forsyth, Rosebud County, Montana.

Status **finished**. GERS `ef0ab277-4a07-4ad5-b402-9126313a9121`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001381.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, white clapboard building
- large, rectangular, wood-framed building; topped with hipped wood shingle roof
- brick chimney pierces the north slope
- front (south) elevation features a one story open porch covered with a hipped roof
- Four squared columns, slightly wider at the bottom than the top
- large gabled dormer that served as the bell tower; extends slightly beyond the plane of the south elevation

## Footprint mismatch

Minor: footprint rectangle 10.36x16.85m recovered from the long edges fits the school including the south porch notch in the polygon; well house/outhouses outside footprint not modeled.

## Gaps

- Manifest total 14.05m overridden: floors-based overestimate; ridge 9.4m, bell dormer 10.9m, lightning rod ~12.4m by photo
- Well house and two outhouses are separate contributing buildings outside this footprint, not modeled
- Placard lettering suggested with blocks, not text geometry
- Side/rear second-story infill shown as wall panels with trim outlines per text

## Judge / review summary

_No judge/review summary recorded in index.yaml._
