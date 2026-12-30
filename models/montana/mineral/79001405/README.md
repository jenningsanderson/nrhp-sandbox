---
nrhp_ref: '79001405'
nrhp_refs_all:
- '79001405'
name: DeBorgia Schoolhouse
state: montana
county: Mineral
county_slug: mineral
city: DeBorgia
address: Thompson Falls DeBorgia Rd.
gers_id: a4082654-87aa-4f66-b25c-523428e43352
status: finished
publishable: true
held_reason: null
lon: -115.34797963999999
lat: 47.38054696
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001405
  review: pipeline/manual-review/79001405-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'False'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/79001405.py
model_file: models/montana/mineral/models-by-gers/a4082654-87aa-4f66-b25c-523428e43352.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -115.34797963999999
  lat: 47.38054696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000897d022846d65cc01b92a4b5b3b04740a8fba5ea43d65cc00f88c6c9b3b0474084aff90244d65cc090824cd7b8b047406531564046d65cc0304c01c4b8b04740897d022846d65cc01b92a4b5b3b04740
  bbox:
  - -115.3480378
  - 47.3804843
  - -115.3478953
  - 47.3806409
  index_anchor_offset_m: 21.8
---

# 79001405 — DeBorgia Schoolhouse

Thompson Falls DeBorgia Rd., DeBorgia, Mineral County, Montana.

Status **finished**. GERS `a4082654-87aa-4f66-b25c-523428e43352`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79001405.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- placards NO.7/PUBLIC SCHOOL/1908 above door not modeled
- dormer gable approximated with planar slopes
- photo shows one small boarded first-floor side window contradicting text 'none on the first'; modeled per photo, conflict labeled

## Judge / review summary

independentReview: recorded (separate agent)
