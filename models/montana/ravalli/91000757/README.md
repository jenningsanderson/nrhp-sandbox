---
nrhp_ref: '91000757'
nrhp_refs_all:
- '91000757'
name: McLaughlin, John, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 105 Main St.
gers_id: 1c8dde06-b9c7-402f-820c-758a634b50cd
status: finished
publishable: true
held_reason: null
lon: -114.09380368
lat: 46.51236892
eave_height_m: 3.45
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000757
  review: pipeline/manual-review/91000757-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 116m2 rect long axis = front-to-rear in rotated grid; main+wing+porch
    composed inside, porch at front end
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000757.py
model_file: models/montana/ravalli/models-by-gers/1c8dde06-b9c7-402f-820c-758a634b50cd.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09380368
  lat: 46.51236892
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ca76741200865cc024134b2597414740b81c548701865cc089aaa97697414740ed74311702865cc04a9fb18a9241474000cf51a200865cc07ac7293a92414740ca76741200865cc024134b2597414740
  bbox:
  - -114.0938776
  - 46.512275
  - -114.0937544
  - 46.5124348
  index_anchor_offset_m: 26.86
---

# 91000757 — McLaughlin, John, House

105 Main St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `1c8dde06-b9c7-402f-820c-758a634b50cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000757.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 116m2 rect long axis = front-to-rear in rotated grid; main+wing+porch composed inside, porch at front end

## Judge / review summary

independentReview: recorded (separate agent)
