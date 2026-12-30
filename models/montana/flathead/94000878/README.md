---
nrhp_ref: '94000878'
nrhp_refs_all:
- '94000878'
name: Continental Oil Company Warehouse and Garage
state: montana
county: Flathead
county_slug: flathead
city: Kalispell
address: 51 First Ave. W. N.
gers_id: 0b4243ff-3e60-4b0e-864d-1755ce1a9e5d
status: finished
publishable: true
held_reason: null
lon: -114.31553282
lat: 48.2001372
eave_height_m: 5.13
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000878.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000878.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000878
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94000878.py
model_file: models/montana/flathead/models-by-gers/0b4243ff-3e60-4b0e-864d-1755ce1a9e5d.gltf
index: models/montana/flathead/index.yaml
anchor:
  lon: -114.31553282
  lat: 48.2001372
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000cad69f692e945cc08664b7859d1948405372f3322f945cc090769263a1194840cc47ad8b36945cc0557ebed29e194840fcfcf7e035945cc0630ad6389b194840cad69f692e945cc08664b7859d194840
  bbox:
  - -114.3158292
  - 48.2000495
  - -114.3153328
  - 48.2002377
  index_anchor_offset_m: 3.61
---

# 94000878 — Continental Oil Company Warehouse and Garage

51 First Ave. W. N., Kalispell, Flathead County, Montana.

Status **finished**. GERS `0b4243ff-3e60-4b0e-864d-1755ce1a9e5d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000878.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- west end of the one-story brick oil warehouse was built in 1903
- The roof is flat, and the cornice is parapeted and has a metal coping
- warehouse sits on a concrete basement. The shed roof over the loading platform is metal
- west wing has a gabled metal roof, arched windows, and a random rubble foundation
- arched basement windows have been bricked in
- To the northeast of the oil warehouse is a large garage

## Gaps

- FOOTPRINT PARTIAL: OSM polygon is warehouse only; garage separate footprint ~33m NE excluded, coordinator needs separate GERS/model. Loading platform/canopy project north beyond footprint.
- Parapet 5.13m Overture retained; west ridge 6.85m photo-ratio; sign lettering omitted (panel only).

## Judge / review summary

_No judge/review summary recorded in index.yaml._
