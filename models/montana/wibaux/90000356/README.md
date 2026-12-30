---
nrhp_ref: '90000356'
nrhp_refs_all:
- '90000356'
name: St. Peter's Catholic Church
state: montana
county: Wibaux
county_slug: wibaux
city: Wibaux
address: W. Orgain Ave.
gers_id: 431ce6d7-159c-4257-9632-197c50771b6e
status: finished
publishable: true
held_reason: null
lon: -104.19162539999999
lat: 46.98746992
eave_height_m: 3.47
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000356
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor/moderate: 25.9x8.8m rectangle fits nave+rear addition overall but does not
    step for projecting entry tower or 1938 shed side additions, which are modeled within the rectangle;
    front-at-south orientation interpreted.'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/90000356.py
model_file: models/montana/wibaux/models-by-gers/431ce6d7-159c-4257-9632-197c50771b6e.gltf
index: models/montana/wibaux/index.yaml
anchor:
  lon: -104.19162539999999
  lat: 46.98746992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000000e260f55420c5ac018c3e62d687e474048388831440c5ac05337bcc5687e474030945d7a450c5ac05db6e743617e4740f581e49d430c5ac0b701e9ac607e47400e260f55420c5ac018c3e62d687e4740
  bbox:
  - -104.1917406
  - 46.9873253
  - -104.1915486
  - 46.9875724
  index_anchor_offset_m: 2.75
---

# 90000356 — St. Peter's Catholic Church

W. Orgain Ave., Wibaux, Wibaux County, Montana.

Status **finished**. GERS `431ce6d7-159c-4257-9632-197c50771b6e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000356.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, wood frame church with front projecting centered steeple, gable roof, scoria over beveled board siding
- projecting, central entryway supports an octagonal steeple with octagonal pyramidal roof, topped by a cruxifix
- arched window inset with narrow, paired, wood frame, double-hung windows and circular light
- Shed roof side additions constructed in 1938 run between the entryway and the side of the church
- Side windows are arched, wood frame double-hung
- rear of the church has a wood frame stained glass window with ribbon windows above, in which are located three circular lights

## Footprint mismatch

Minor/moderate: 25.9x8.8m rectangle fits nave+rear addition overall but does not step for projecting entry tower or 1938 shed side additions, which are modeled within the rectangle; front-at-south orientation interpreted.

## Gaps

- Side window count (5/side) inferred; ivy obscures bays in photos and ivy itself not modeled
- Front placed at south end (W. Orgain Ave interpretation); orientation not dimensioned in text
- Heights by photo proportion (eave 4.6m, ridge 8.6m, cross 14.0m)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
