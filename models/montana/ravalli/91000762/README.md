---
nrhp_ref: '91000762'
nrhp_refs_all:
- '91000762'
name: Stevensville Feed Mill
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 407 Main St.
gers_id: a98d4f48-9b7e-4db4-a764-b2a1e587e8e9
status: finished
publishable: true
held_reason: null
lon: -114.09424013333334
lat: 46.50798966666667
eave_height_m: 4.99
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000762.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000762.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000762
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Major/complex: Overture polygon 36.8x30.4m is the whole complex including non-contributing
    boiler/storage; modeled contributing complex (two false-front buildings + connector + elevator/silos/bins)
    within footprint extremes, east front/north/south/west edges rooted, non-contributing parts left empty.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000762.py
model_file: models/montana/ravalli/models-by-gers/a98d4f48-9b7e-4db4-a764-b2a1e587e8e9.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09424013333334
  lat: 46.50798966666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000900000013d6c6d809865cc0cd49deef0641474013d6c6d809865cc0108d936703414740e5a2b5fd06865cc0108d936703414740e5a2b5fd06865cc0052dc9a6014147401c80684103865cc0706df2a5014147405220fd4003865cc0d72da7a90a4147407193ac1e0b865cc06ced7daa0a4147403cf3171f0b865cc0cd49deef0641474013d6c6d809865cc0cd49deef06414740
  bbox:
  - -114.0944288
  - 46.5078628
  - -114.0939486
  - 46.508138
  index_anchor_offset_m: 7.24
---

# 91000762 — Stevensville Feed Mill

407 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `a98d4f48-9b7e-4db4-a764-b2a1e587e8e9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000762.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- Two front-facing, singlestory, wood frame, gable-roofed buildings
- present stepped parapet false fronts to the street
- galvanized, corrugated iron roofs and wooden weatherboard siding
- false-front of this building faces east toward Main Street
- second false-fronted building was constructed 19' south of the original feed mill
- features a higher stepped parapet, a single entrance door on the east, and a single upper window centered in the parapet

## Footprint mismatch

Major/complex: Overture polygon 36.8x30.4m is the whole complex including non-contributing boiler/storage; modeled contributing complex (two false-front buildings + connector + elevator/silos/bins) within footprint extremes, east front/north/south/west edges rooted, non-contributing parts left empty.

## Gaps

- Non-contributing ca.1973 boiler room and 1985 equipment storage building omitted.
- Mechanical elevator skeletal leg/wheel and diagonal ducts simplified to headhouse + leg to 50ft; sign lettering omitted (blank/checkerboard panels only).
- South building removed 6-light windows modeled as blank front per photo p.3; covered side windows as blank panels.
- Exact split of footprint middle/west blocks among elevator, bins and non-contributing parts is interpretation of text+photos.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
