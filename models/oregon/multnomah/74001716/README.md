---
nrhp_ref: '74001716'
nrhp_refs_all:
- '74001716'
name: Bybee-Howell House
state: oregon
county: Multnomah
county_slug: multnomah
city: Sauvie Island
address: Off Sauvie Island Rd.
gers_id: 552f881f-d88c-4229-bdc6-545a0542b73e
status: finished
publishable: true
held_reason: null
lon: -122.81886019999999
lat: 45.64137214
eave_height_m: 6.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001716.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001716.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001716
  review: pipeline/manual-review/74001716-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001716.py
model_file: models/oregon/multnomah/models-by-gers/552f881f-d88c-4229-bdc6-545a0542b73e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.81886019999999
  lat: 45.64137214
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e83baefc68b45ec060a4614216d246405ba43fea65b45ec0233ec10f18d246409cd54c0867b45ec069de16d11bd24640f3cc261b6ab45ec0a544b7031ad24640e83baefc68b45ec060a4614216d24640
  bbox:
  - -122.8189762
  - 45.6413043
  - -122.8187204
  - 45.6414739
  index_anchor_offset_m: 2.09
---

# 74001716 — Bybee-Howell House

Off Sauvie Island Rd., Sauvie Island, Multnomah County, Oregon.

Status **finished**. GERS `552f881f-d88c-4229-bdc6-545a0542b73e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001716.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
