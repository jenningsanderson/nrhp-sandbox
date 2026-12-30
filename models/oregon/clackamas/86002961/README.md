---
nrhp_ref: '86002961'
nrhp_refs_all:
- '86002961'
name: Knight, William, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Canby
address: 525 S.W. Fourth Ave.
gers_id: a149f4fe-2ae7-438e-95d3-b196f1c85d6b
status: finished
publishable: true
held_reason: null
lon: -122.69603040909091
lat: 45.25789670909091
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002961.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002961.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002961
  review: pipeline/manual-review/86002961-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86002961.py
model_file: models/oregon/clackamas/models-by-gers/a149f4fe-2ae7-438e-95d3-b196f1c85d6b.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.69603040909091
  lat: 45.25789670909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000e87b574e8cac5ec00a9c114a04a1464065e256418cac5ec08d38ae9003a146408e475ff78cac5ec01cc5837703a14640a0281ab58cac5ec02a2389b9ffa04640e2efcd258bac5ec08987e6f0ffa0464083fe9d488bac5ec00b8edce401a14640f5b97fd18aac5ec0ac85a3f501a14640c54ceceb8aac5ec022ca726d03a146406bbccf4c8bac5ec0d5d0066003a146403633445f8bac5ec04b8b9f6b04a14640e87b574e8cac5ec00a9c114a04a14640
  bbox:
  - -122.6961039
  - 45.2578041
  - -122.6959728
  - 45.2579474
  index_anchor_offset_m: 0.68
---

# 86002961 — Knight, William, House

525 S.W. Fourth Ave., Canby, Clackamas County, Oregon.

Status **finished**. GERS `a149f4fe-2ae7-438e-95d3-b196f1c85d6b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002961.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
