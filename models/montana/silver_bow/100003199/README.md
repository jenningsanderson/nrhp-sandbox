---
nrhp_ref: '100003199'
nrhp_refs_all:
- '100003199'
name: Shaffer's Chapel African Methodist Episcopal Church
state: montana
county: Silver Bow
county_slug: silver_bow
city: Butte
address: 602 S Idaho
gers_id: 31ff7344-04e5-4a7f-9640-5076795b68cf
status: finished
publishable: true
held_reason: null
lon: -112.5401022
lat: 46.0067168
eave_height_m: 4.33
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003199
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: OSM rectangle (13.9x9.4m) merges tower+main with no tower projection; main inset
    west so tower projects at NW corner within the rectangle. East basement shed entry projects ~0.95m
    beyond footprint east edge, as in text/photo.
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100003199.py
model_file: models/montana/silver_bow/models-by-gers/31ff7344-04e5-4a7f-9640-5076795b68cf.gltf
index: models/montana/silver_bow/index.yaml
anchor:
  lon: -112.5401022
  lat: 46.0067168
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000007ac7293a92225cc0be9f1a2fdd004740a94bc63192225cc090831266da00474069c4cc3e8f225cc0317bd976da0047403a4030478f225cc05f97e13fdd0047407ac7293a92225cc0be9f1a2fdd004740
  bbox:
  - -112.540175
  - 46.006665
  - -112.539993
  - 46.006752
  index_anchor_offset_m: 1.68
---

# 100003199 — Shaffer's Chapel African Methodist Episcopal Church

602 S Idaho, Butte, Silver Bow County, Montana.

Status **finished**. GERS `31ff7344-04e5-4a7f-9640-5076795b68cf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003199.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story, rectangular, front gable building
- rectangular bell tower that projects from the northwest corner of the building
- steep-slope gable roof topped with red ribbed metal roofing, stucco overlaying the brick walls
- The entrance to the church appears on the south elevation of the tower
- tower is now capped by a low-pitched pyramidal roof
- The north elevation contains four windows set symmetrically

## Footprint mismatch

OSM rectangle (13.9x9.4m) merges tower+main with no tower projection; main inset west so tower projects at NW corner within the rectangle. East basement shed entry projects ~0.95m beyond footprint east edge, as in text/photo.

## Gaps

- Separate Photos PDF absent (fetch returned 1,965B PNG placeholder, removed); photos viewed embedded in nomination Text PDF pp.30,32-34.
- Ridge 7.6m inferred by photo proportion from Overture eave height 4.33m; tower cap 6.7m.
- Stucco approximated with ashlar texture; ribbed metal roof is flat colour, no ribs; boarded east north window shown as trim panel.
- Former apse/parsonage (removed) not modeled; current form per 2018 photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
