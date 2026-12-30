---
nrhp_ref: '100007922'
nrhp_refs_all:
- '100007922'
name: River View Dairy Barn
state: montana
county: Glacier
county_slug: glacier
city: Cut Bank
address: 1/2 mi. northwest of Cut Bank off Corrigeux Rd.
gers_id: 1bdded14-def9-4548-b683-871088d3dca7
status: finished
publishable: true
held_reason: null
lon: -112.34799766
lat: 48.64403376
eave_height_m: 5.0
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007922
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: 'Good overall fit: ML rectangle 13.7x17.0m followed as-is (long axis ~N-S). Hay
    dormer and cupola project above roof only; no footprint inset shown in polygon.'
  gaps_count: 5
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100007922.py
model_file: models/montana/glacier/models-by-gers/1bdded14-def9-4548-b683-871088d3dca7.gltf
index: models/montana/glacier/index.yaml
anchor:
  lon: -112.34799766
  lat: 48.64403376
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000d012bfbd46165cc0d40330af6d524840a8cd93c643165cc0da3631c96d5248404ee152df43165cc0d780adb77252484077267ed646165cc0660d839e72524840d012bfbd46165cc0d40330af6d524840
  bbox:
  - -112.3480736
  - 48.6439723
  - -112.3478867
  - 48.6441259
  index_anchor_offset_m: 2.14
---

# 100007922 — River View Dairy Barn

1/2 mi. northwest of Cut Bank off Corrigeux Rd., Cut Bank, Glacier County, Montana.

Status **finished**. GERS `1bdded14-def9-4548-b683-871088d3dca7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007922.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- SHPO NR-map photo 24GL1766: red gambrel dairy barn, shingle gambrel roof, louvered cupola, cross-gable hay dormer with paired hay doors, small square windows, white corner boards
- Listed 2022-07-07, SG100007922 (NPS Weekly List 2022-07-08)
- 1/2 mi. northwest of Cut Bank off Corrigeux Rd.

## Footprint mismatch

Good overall fit: ML rectangle 13.7x17.0m followed as-is (long axis ~N-S). Hay dormer and cupola project above roof only; no footprint inset shown in polygon.

## Gaps

- NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked 2026-12-17 sequentially with 2s pauses); no nomination text/photos read. Montana SHPO ArcGIS nomination-PDF download approval timed out 2026-12-17 and was not retried - needs user approval to fetch the final nomination for verification.
- Evidence is a single Montana SHPO NR-map photograph (24GL1766.PNG) + ML footprint; unseen west/north elevations inferred
- Principal long side taken as east (toward Cut Bank/Corrigeux Rd); photo compass orientation unverified
- Heights by photo proportion: eave 4.3/ridge 8.9/cupola 10.3m; manifest area-default 5.0/7.68m rejected as too low for gambrel hay loft
- Hay-dormer roof slopes blend into gambrel shingles in render, as in photo; dormer depth approximate

## Judge / review summary

_No judge/review summary recorded in index.yaml._
