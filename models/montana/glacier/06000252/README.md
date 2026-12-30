---
nrhp_ref: '06000252'
nrhp_refs_all:
- '06000252'
name: Babb--Piegan, Montana, Inspection Station
state: montana
county: Glacier
county_slug: glacier
city: Babb
address: US 89 near United States and Canada Border
gers_id: 7cbdddd8-0357-47c1-a061-a26c9d75708d
status: finished
publishable: true
held_reason: null
lon: -113.38075866666667
lat: 48.99314282666667
eave_height_m: 5.0
total_height_m: 10.43
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000252
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06000252.py
model_file: models/montana/glacier/models-by-gers/7cbdddd8-0357-47c1-a061-a26c9d75708d.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -113.38075866666667
  lat: 48.99314282666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000f000000b1474d605f585cc033970ae01c7f4840f21c363660585cc04402fc091d7f4840b1fcf9b660585cc00bb43ba4187f484077d613025e585cc047b87f1b187f4840b80d59935d585cc09e95b4e21b7f48405f0dabd35c585cc075e8f4bc1b7f48405a396a3b5c585cc0cb91dfec207f48401e3526c45c585cc06684b707217f4840d1b1834a5c585cc04673092c257f48408e18e2fd5d585cc094c89981257f4840d63a71395e585cc0b28b587a237f4840f9f6ae415f585cc0bef15aae237f48401195a1855f585cc048991e5e217f4840882760e05e585cc09c69673d217f4840b1474d605f585cc033970ae01c7f4840
  bbox:
  - -113.380903
  - 48.9929232
  - -113.3806294
  - 48.9933321
  index_anchor_offset_m: 2.7
---

# 06000252 — Babb--Piegan, Montana, Inspection Station

US 89 near United States and Canada Border, Babb, Glacier County, Montana.

Status **finished**. GERS `7cbdddd8-0357-47c1-a061-a26c9d75708d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000252.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- symmetrical two-story building with garage
- resemble log cabin in the platform frame
- main facade faces east and overlooks U.S. 89
- approximately 144' x 35' in size, has a side gable roof
- faced with half-logs
- painted dark brown with heavy white chinking in between the logs

## Gaps

- No Overture height; main eave 6.3/ridge 9.1, garage eave 3.3/ridge 5.4, chimneys 10.43 by photo proportion
- Rear shed-projection additions simplified (south full-length addition + north wood-room projection as shed blocks, board siding not distinguished)
- Saddle-notched log corners and rafter tails only suggested (east eave tails modeled); batten-door detail simplified
- Footprint uv fits 144ft length and set-back garage wings; rear projection extents from polygon

## Judge / review summary

_No judge/review summary recorded in index.yaml._
