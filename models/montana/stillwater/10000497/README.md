---
nrhp_ref: '10000497'
nrhp_refs_all:
- '10000497'
name: United Methodist Episcopal Church
state: montana
county: Stillwater
county_slug: stillwater
city: Park City
address: SE Corner of Clark St and Second Ave
gers_id: a53fa712-7730-4ac0-8d47-1243d43eab3f
status: finished
publishable: true
held_reason: null
lon: -108.91520572857142
lat: 45.63048312857143
eave_height_m: 2.62
total_height_m: 11.59
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000497
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/10000497.py
model_file: models/montana/stillwater/models-by-gers/a53fa712-7730-4ac0-8d47-1243d43eab3f.gltf
index: models/montana/stillwater/index.yaml
anchor:
  lon: -108.91520572857142
  lat: 45.63048312857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000a88aa9f4933a5bc003644392b4d04640af642200933a5bc0abb420efb0d0464027e60fbc903a5bc0a51fc319b2d0464056500768913a5bc021d912a8b4d04640eaf29ce3923a5bc0aa7a9ee4b3d04640b5ae2c2c933a5bc0f1b09af8b4d04640a88aa9f4933a5bc003644392b4d04640
  bbox:
  - -108.9152805
  - 45.6303996
  - -108.9150839
  - 45.6305228
  index_anchor_offset_m: 3.2
---

# 10000497 — United Methodist Episcopal Church

SE Corner of Clark St and Second Ave, Park City, Stillwater County, Montana.

Status **finished**. GERS `a53fa712-7730-4ac0-8d47-1243d43eab3f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000497.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular chapel with a gable roof and a two-story corner bell tower with a pyramidal roof
- shingled bell tower at the northwest corner
- pyramidal roof with flared eaves
- vented bell enclosure, and lower shingled apron
- topped with a metal cross
- Irregularly coursed rough cut sandstone blocks

## Gaps

- Photos PDF is NPS not-digitized placeholder; photos viewed are embedded in Text PDF pp.27-29 (Photos #0002-#0004), labeled as such.
- Heights by photo proportion only (no dimensions in text); Overture height 2.62 m rejected.
- Wheelchair ramp, plaques detail and interior not modeled; bell represented as roundel above door.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
