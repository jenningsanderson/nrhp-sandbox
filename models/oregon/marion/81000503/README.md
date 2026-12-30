---
nrhp_ref: '81000503'
nrhp_refs_all:
- '81000503'
name: Scheurer, William Riley, House
state: oregon
county: Marion
county_slug: marion
city: Butteville
address: 23707 1st St., NE
gers_id: 0153f2ff-6412-495d-bbf7-208272a72217
status: finished
publishable: true
held_reason: null
lon: -122.8435052
lat: 45.26211591818182
eave_height_m: 6.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000503
  review: pipeline/manual-review/81000503-REVIEW.md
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
source_script: pipeline/manual/81000503.py
model_file: models/oregon/marion/models-by-gers/0153f2ff-6412-495d-bbf7-208272a72217.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.8435052
  lat: 45.26211591818182
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000005c2f979efab55ec0ff5bc98e8da146408563f1f6fbb55ec0e1849dbd8ea146404f368a51fcb55ec0702b18f08da1464008e34cb8fcb55ec03afeb04a8ea14640678cc525fdb55ec0237a63528da14640c0023d79fdb55ec04c55359c8da1464025f6bf12feb55ec006c314408ca146409dd66d50fbb55ec037397cd289a146403282d778fab55ec02a858abb8ba14640804a9528fbb55ec02338e4558ca146405c2f979efab55ec0ff5bc98e8da14640
  bbox:
  - -122.8436324
  - 45.2620185
  - -122.8434126
  - 45.2621686
  index_anchor_offset_m: 3.74
---

# 81000503 — Scheurer, William Riley, House

23707 1st St., NE, Butteville, Marion County, Oregon.

Status **finished**. GERS `0153f2ff-6412-495d-bbf7-208272a72217`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000503.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable independentReview: recorded (separate agent)
