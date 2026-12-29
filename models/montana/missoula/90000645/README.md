---
nrhp_ref: '90000645'
nrhp_refs_all:
- '90000645'
name: Brunswick Hotel
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 223 Railroad St.
gers_id: 32e4711f-c941-4473-8f40-a4317236a8e4
status: finished
publishable: true
held_reason: null
lon: -113.9944407
lat: 46.8763375
eave_height_m: 7.69
total_height_m: 7.69
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000645.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000645.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000645
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000645.py
model_file: models/montana/missoula/models-by-gers/32e4711f-c941-4473-8f40-a4317236a8e4.gltf
index: models/montana/missoula/index.yaml
---

# 90000645 — Brunswick Hotel

223 Railroad St., Missoula, Missoula County, Montana.

Status **finished**. GERS `32e4711f-c941-4473-8f40-a4317236a8e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000645.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- two-story, triangular-shaped building
- painted stretcher bond, low-fire brick
- clipped corner, a flat roof with a dentilated cornice
- seven northside bays, two westside bays, six southside bays, all separated by brick pilasters
- upstairs windows are narrow with two-tiered header relief arches with sandstone sills
- windows on the south side of the building have been infilled with brick

## Gaps

- FOOTPRINT MISMATCH (major, provisional low match): footprint clipped corner is EAST/SE, text+photo p.1 put clipped corner+balcony at SW between west and south facades. Balcony/arched door/storefront placed on footprint clipped edge for recognition plus small SW balcony per text; coordinator re-match/verify.
- Sign lettering modeled as dark panel only, no text geometry.
- Pilasters same brick material, read mainly by capitals/shadow; NW recessed entry simplified.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
