---
nrhp_ref: 08000823
nrhp_refs_all:
- 08000823
name: Libby High School
state: montana
county: Lincoln
county_slug: lincoln
city: Libby
address: SW. corner of Mineral Ave. and E. Lincoln Blvd.
gers_id: 20a9e9f8-7442-4a37-b516-b6a676326556
status: finished
publishable: true
held_reason: null
lon: -115.5535345
lat: 48.39087854
eave_height_m: 8.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000823.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000823.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000823
  review: pipeline/manual-review/08000823-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 36x14m rect = main block only vs T-shaped school+wing; rooted, flagged,
    not held (correct building, partial polygon)
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/08000823.py
model_file: models/montana/lincoln/models-by-gers/20a9e9f8-7442-4a37-b516-b6a676326556.gltf
index: models/montana/lincoln/index.yaml
anchor:
  lon: -115.5535345
  lat: 48.39087854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000885b4fbe6ae35cc0c8c0f000053248401245926a69e35cc0a2201dc308324840f02774a870e35cc07661b5430d324840663e31fc71e35cc09c01898109324840885b4fbe6ae35cc0c8c0f00005324840
  bbox:
  - -115.5538321
  - 48.3907777
  - -115.5533091
  - 48.3910298
  index_anchor_offset_m: 26.51
---

# 08000823 — Libby High School

SW. corner of Mineral Ave. and E. Lincoln Blvd., Libby, Lincoln County, Montana.

Status **finished**. GERS `20a9e9f8-7442-4a37-b516-b6a676326556`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000823.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 36x14m rect = main block only vs T-shaped school+wing; rooted, flagged, not held (correct building, partial polygon)

## Gaps

- TEXT-ONLY/SUBSTITUTE: Photos PDF not digitized; used Text-PDF historic photos
- T stem + gym/auditorium wing absent from footprint, not modeled; pavilion inset

## Judge / review summary

independentReview: recorded (separate agent)
