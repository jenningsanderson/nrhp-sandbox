---
nrhp_ref: '95001577'
nrhp_refs_all:
- '95001577'
name: Swanson Boathouse
state: montana
county: Glacier
county_slug: glacier
city: East Glacier
address: E shore of Two Medicine Lake, Glacier NP
gers_id: 65117029-c6f4-4107-8a88-ea6cadff0eb6
status: finished
publishable: true
held_reason: null
lon: -113.36967899999999
lat: 48.483179840000005
eave_height_m: 5.0
total_height_m: 5.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001577
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/95001577.py
model_file: models/montana/glacier/models-by-gers/65117029-c6f4-4107-8a88-ea6cadff0eb6.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.36967899999999
  lat: 48.483179840000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000751ce49aa7575cc0dec435e3d93d4840e46c95bbaa575cc0c0c52f61d93d484085364aa8aa575cc02d544843d73d48406fe9e280a7575cc0b59377c4d73d4840751ce49aa7575cc0dec435e3d93d4840
  bbox:
  - -113.3697957
  - 48.4831318
  - -113.3695986
  - 48.4832119
  index_anchor_offset_m: 1.63
---

# 95001577 — Swanson Boathouse

E shore of Two Medicine Lake, Glacier NP, East Glacier, Glacier County, Montana.

Status **finished**. GERS `65117029-c6f4-4107-8a88-ea6cadff0eb6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95001577.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- one-story log-frame building with a long rectangular footprint oriented perpendicular to the lake shore
- log framing system is exposed and infilled with eight-inch vertical planks
- Composition sheeting covers the frontgable roof
- constructed on a series of stone piers
- rear (east) elevation contains a pedestrian door
- gable end features an exposed log king truss

## Gaps

- Height override: manifest area-default eave 5.0/total 6.82m unsourced; eave 3.3/ridge 5.35m by photo proportion.
- Boat-launch rails extend west beyond footprint toward lake (text/photo), length approximated.
- King-truss diagonals approximated with stepped log segments; interior trusses/launch (p.5) not modeled.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
