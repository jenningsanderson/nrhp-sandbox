---
nrhp_ref: '91000749'
nrhp_refs_all:
- '91000749'
name: Landram, John A., House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 113 College St.
gers_id: c78de2ca-9b1e-4576-a3c3-254a046015b4
status: finished
publishable: true
held_reason: null
lon: -114.09064812222222
lat: 46.51158813333333
eave_height_m: 4.74
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000749
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: 'Minor: OSM footprint (14.6x7.8m incl. porch/rear addition, south bay simplified
    to a long south wall segment) interpreted as main u-2.8..5.2 + east porch + narrower rear addition;
    modeled south square bay protrudes ~0.6m beyond the footprint south line. Join confidence in manifest
    is low/provisional.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000749.py
model_file: models/montana/ravalli/models-by-gers/c78de2ca-9b1e-4576-a3c3-254a046015b4.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09064812222222
  lat: 46.51158813333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000900000068380ab5cb855cc0733a7fc97c414740eaae91c9ce855cc0cc2324777d4147408ad46afece855cc0af867ab07b41474061133e00ce855cc050221d797b414740a2ebc20fce855cc074e492f47a4147404417d4b7cc855cc0208a13a97a414740085b47b0cc855cc0e529abe97a4147400f7adbf1cb855cc0d3beb9bf7a41474068380ab5cb855cc0733a7fc97c414740
  bbox:
  - -114.0907589
  - 46.5115558
  - -114.0905583
  - 46.5116414
  index_anchor_offset_m: 1.93
---

# 91000749 — Landram, John A., House

113 College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `c78de2ca-9b1e-4576-a3c3-254a046015b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000749.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- rectangular, 1^-story, gambrel-roofed Dutch Colonial Revival style house is sheathed in wood shingles
- A full width front porch spans the east elevation and is supported by four simple square posts
- A brick chimney is centered in the main gambrel roof
- On the south elevation, a square bay protrudes from the side wall
- gambrel roof is finished with a boxed cornice, return gambrel ends and a wide frieze
- windows throughout the house are 1-over-l, double-hung units set singly or in pairs

## Footprint mismatch

Minor: OSM footprint (14.6x7.8m incl. porch/rear addition, south bay simplified to a long south wall segment) interpreted as main u-2.8..5.2 + east porch + narrower rear addition; modeled south square bay protrudes ~0.6m beyond the footprint south line. Join confidence in manifest is low/provisional.

## Gaps

- North elevation fenestration inferred (not photographed)
- Colors estimated from B/W photo (weathered shingle siding)
- Heights by photo proportion; Overture ML 4.74m and manifest total 8.17m rejected as too tall
- Rear shed additions simplified; outbuildings not modeled (separate resources)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
