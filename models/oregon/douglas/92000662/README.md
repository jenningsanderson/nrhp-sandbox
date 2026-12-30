---
nrhp_ref: '92000662'
nrhp_refs_all:
- '92000662'
name: US Coast Guard Station--Umpqua River, Administration and Equipment Buildings
state: oregon
county: Douglas
county_slug: douglas
city: Winchester Bay
address: Douglas Co. Rd. 87
gers_id: fb454b96-371c-4e32-8171-b2764101a6f6
status: finished
publishable: true
held_reason: null
lon: -124.19801561
lat: 43.663798845
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000662.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000662.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000662
  review: pipeline/manual-review/92000662-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: front dormer raised into roof slope (was buried), portico
    retained, azimuth to front; equipment building separate south, not in footprint (caveat retained)'
sculpt: sculpt.py
source_script: pipeline/manual/92000662.py
model_file: models/oregon/douglas/models-by-gers/fb454b96-371c-4e32-8171-b2764101a6f6.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -124.19801561
  lat: 43.663798845
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000014000000effa71a0ac0c5fc08c9fc6bdf9d44540f5b7a926ad0c5fc0aa42a8f7f9d445407eb2bd71ad0c5fc0f23c5d82f8d44540b30a9b01ae0c5fc0e19524cff5d44540428067d6ad0c5fc0171fb0bcf5d44540609912a4ad0c5fc0f9a9e0a6f5d44540e3772ee7ad0c5fc0d08c8f60f4d4454031d3f6afac0c5fc0608f2edbf3d44540fbd63d68ac0c5fc0d0a0fc38f5d44540f0e604c8ab0c5fc08f835cf3f4d445408a7db89aab0c5fc0e19524cff5d4454031074147ab0c5fc0e26712abf5d4454031c22511ab0c5fc088a647aef6d44540fcdc75dbaa0c5fc040225cb7f7d445402bbd361bab0c5fc0db1434d2f7d44540cc58d9e3aa0c5fc0e68ea3def8d44540f073d76dab0c5fc098f15b19f9d44540a31e4718ab0c5fc08ce145bafad44540b4e2c050ac0c5fc0265e5441fbd44540effa71a0ac0c5fc08c9fc6bdf9d44540
  bbox:
  - -124.1981205
  - 43.6636919
  - -124.1979283
  - 43.6639177
  index_anchor_offset_m: 0.6
---

# 92000662 — US Coast Guard Station--Umpqua River, Administration and Equipment Buildings

Douglas Co. Rd. 87, Winchester Bay, Douglas County, Oregon.

Status **finished**. GERS `fb454b96-371c-4e32-8171-b2764101a6f6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000662.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: front dormer raised into roof slope (was buried), portico retained, azimuth to front; equipment building separate south, not in footprint (caveat retained)
