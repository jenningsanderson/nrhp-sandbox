---
nrhp_ref: '91000151'
nrhp_refs_all:
- '91000151'
name: DeSmet Schoolhouse
state: montana
county: Missoula
county_slug: missoula
city: Missoula
address: 6105 Old Hwy. 10 W.
gers_id: 0c980dfa-5db6-4420-9259-3ba96cf5b9f4
status: finished
publishable: true
held_reason: null
lon: -114.0974142
lat: 46.9294726
eave_height_m: 3.95
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000151
  review: pipeline/manual-review/91000151-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: Footprint 16.8 x 8.0m (134 m2, OSM w844413490, exact address match 6105) includes
    main block + rear addition as one rectangle; modeled as brick main (NE 11m) + near-full-width clapboard
    addition (SW, Photo p.3) inside that outline per Photos pp.3,7.
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000151.py
model_file: models/montana/missoula/models-by-gers/0c980dfa-5db6-4420-9259-3ba96cf5b9f4.gltf
index: models/montana/missoula/index.yaml
anchor:
  lon: -114.0974142
  lat: 46.9294726
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000008e03af963b865cc003b68311fb764740e00f3fff3d865cc00a0f9a5df77647403a75e5b33c865cc0f9d7f2caf5764740e868554b3a865cc0f17edc7ef97647408e03af963b865cc003b68311fb764740
  bbox:
  - -114.097534
  - 46.929376
  - -114.097308
  - 46.929537
  index_anchor_offset_m: 10.69
---

# 91000151 — DeSmet Schoolhouse

6105 Old Hwy. 10 W., Missoula, Missoula County, Montana.

Status **finished**. GERS `0c980dfa-5db6-4420-9259-3ba96cf5b9f4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000151.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 16.8 x 8.0m (134 m2, OSM w844413490, exact address match 6105) includes main block + rear addition as one rectangle; modeled as brick main (NE 11m) + near-full-width clapboard addition (SW, Photo p.3) inside that outline per Photos pp.3,7.

## Gaps

- Noncontributing resource on property excluded; addition is contributing-era 1933 fabric modeled in outline
- 4/4 sash lights, transom, cornerboards not modeled at scale
- Brick/shingle colours from text (red brick, wood shingle); B/W photos

## Judge / review summary

independentReview: recorded (separate agent)
