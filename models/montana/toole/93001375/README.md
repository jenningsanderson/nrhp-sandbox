---
nrhp_ref: '93001375'
nrhp_refs_all:
- '93001375'
name: Bethany Lutheran Church
state: montana
county: Toole
county_slug: toole
city: Oilmont
address: 0.25 mi. S of Gus Blaze Rd.
gers_id: 11161fc4-7681-4b91-8e1e-344314172024
status: finished
publishable: true
held_reason: null
lon: -111.64508000000001
lat: 48.6938354
eave_height_m: 5.0
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001375
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'ML footprint 13.6x5.4m E-W fits nave+tower and is used as-is. Manifest heights
    (eave 5.0m area-default, total 10.39m) rejected: eave 3.5m, ridge 5.4m, pyramid apex 11.0m, finial
    12.3m by photo proportion against double doors.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/93001375.py
model_file: models/montana/toole/models-by-gers/11161fc4-7681-4b91-8e1e-344314172024.gltf
index: models/montana/toole/index.yaml
anchor:
  lon: -111.64508000000001
  lat: 48.6938354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000500000052ee3ec747e95bc042959a3dd05848401b2b31cf4ae95bc042959a3dd05848401b2b31cf4ae95bc061e28fa2ce58484052ee3ec747e95bc061e28fa2ce58484052ee3ec747e95bc042959a3dd0584840
  bbox:
  - -111.645191
  - 48.693806
  - -111.645006
  - 48.693855
  index_anchor_offset_m: 1.46
---

# 93001375 — Bethany Lutheran Church

0.25 mi. S of Gus Blaze Rd., Oilmont, Toole County, Montana.

Status **finished**. GERS `11161fc4-7681-4b91-8e1e-344314172024`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001375.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- single-story wood frame building
- vernacular gable-roofed form with a vestibule front
- dominated by a large square tower on the east end
- tower terminates in a square steeple, skirted and capped by a pyramidal roof, crowned by a tall, knobbed finial
- Each side of the steeple has a louvered vent
- series of three windows are symmetrically placed along the main body

## Footprint mismatch

ML footprint 13.6x5.4m E-W fits nave+tower and is used as-is. Manifest heights (eave 5.0m area-default, total 10.39m) rejected: eave 3.5m, ridge 5.4m, pyramid apex 11.0m, finial 12.3m by photo proportion against double doors.

## Gaps

- Red-brick chimney shares dark accent material with doors/louvers (4-material palette)
- Boarded upper tower window as trim panel
- Heights by photo proportion, not surveyed
- Interior/reunion photos not used for geometry

## Judge / review summary

_No judge/review summary recorded in index.yaml._
