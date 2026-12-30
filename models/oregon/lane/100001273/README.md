---
nrhp_ref: '100001273'
nrhp_refs_all:
- '100001273'
name: Clearwater, Jacob, House
state: oregon
county: Lane
county_slug: lane
city: Springfield
address: 1656 Clearwater Ln.
gers_id: d80a003d-1ecb-4e75-97b3-3d19fb6936fd
status: finished
publishable: true
held_reason: null
lon: -122.95120127999999
lat: 44.026379739999996
eave_height_m: 4.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001273
  review: pipeline/manual-review/100001273-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100001273.py
model_file: models/oregon/lane/models-by-gers/d80a003d-1ecb-4e75-97b3-3d19fb6936fd.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -122.95120127999999
  lat: 44.026379739999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001c12adcbdfbc5ec021b2a3cc610346404bec3598e1bc5ec0dabd26b561034640f8d6d182e1bc5ec0702d49545e034640c9fc48b6dfbc5ec0b821c66b5e0346401c12adcbdfbc5ec021b2a3cc61034640
  bbox:
  - -122.9512692
  - 44.0263162
  - -122.9511543
  - 44.0264221
  index_anchor_offset_m: 1.43
---

# 100001273 — Clearwater, Jacob, House

1656 Clearwater Ln., Springfield, Lane County, Oregon.

Status **finished**. GERS `d80a003d-1ecb-4e75-97b3-3d19fb6936fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001273.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
