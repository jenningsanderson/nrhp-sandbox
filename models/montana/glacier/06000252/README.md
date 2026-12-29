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
lon: -113.3807248
lat: 48.993133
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
