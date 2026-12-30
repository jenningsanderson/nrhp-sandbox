---
nrhp_ref: '86002933'
nrhp_refs_all:
- '86002933'
name: O'Brien, William, House
state: montana
county: Madison
county_slug: madison
city: Sheridan
address: 114 E. Poppleton
gers_id: 0201efa5-d48f-4488-9b5f-489ce544e9c5
status: finished
publishable: true
held_reason: null
lon: -112.195053
lat: 45.4545366
eave_height_m: 6.35
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002933.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002933.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002933
  review: pipeline/manual-review/86002933-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 80m2 rect; composed front block+rear wing+bay inside envelope
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002933.py
model_file: models/montana/madison/models-by-gers/0201efa5-d48f-4488-9b5f-489ce544e9c5.gltf
index: models/montana/madison/index.yaml
anchor:
  lon: -112.195053
  lat: 45.4545366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000317903cc7c0c5cc02a3bfda02eba4640bb48a12c7c0c5cc013471e882cba464015c8ec2c7a0c5cc08f34b8ad2dba46408cf84ecc7a0c5cc076a4face2fba4640317903cc7c0c5cc02a3bfda02eba4640
  bbox:
  - -112.195117
  - 45.454484
  - -112.194957
  - 45.454584
  index_anchor_offset_m: 15.01
---

# 86002933 — O'Brien, William, House

114 E. Poppleton, Sheridan, Madison County, Montana.

Status **finished**. GERS `0201efa5-d48f-4488-9b5f-489ce544e9c5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002933.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 80m2 rect; composed front block+rear wing+bay inside envelope

## Judge / review summary

independentReview: recorded (separate agent)
