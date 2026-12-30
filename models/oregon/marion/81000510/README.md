---
nrhp_ref: '81000510'
nrhp_refs_all:
- '81000510'
name: Old Garfield School
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 528 Cottage St., NE
gers_id: a72404b3-5093-4a97-bec0-58fe8e551444
status: finished
publishable: true
held_reason: null
lon: -123.03089503999999
lat: 44.9434471
eave_height_m: 10.7
total_height_m: 14.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000510.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000510.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000510
  review: pipeline/manual-review/81000510-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000510.py
model_file: models/oregon/marion/models-by-gers/a72404b3-5093-4a97-bec0-58fe8e551444.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03089503999999
  lat: 44.9434471
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ab06616ef7c15ec0d74bf84ac57846407959130bfcc15ec00b11cbc1c778464060f76750fec15ec02d90453fbf78464092a4b5b3f9c15ec0f9ca72c8bc784640ab06616ef7c15ec0d74bf84ac5784640
  bbox:
  - -123.0311471
  - 44.9432612
  - -123.030727
  - 44.9435961
  index_anchor_offset_m: 3.89
---

# 81000510 — Old Garfield School

528 Cottage St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `a72404b3-5093-4a97-bec0-58fe8e551444`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000510.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint is plain rectangle: H-plan notches/longitudinal twin hip volumes not captured, single hip + dormers approximate; blind easterly side bays not distinguished
- Overture heightM 12.13 between eave 10.7 and ridge 14.1 (lidar mid-roof); ridge estimated

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)
