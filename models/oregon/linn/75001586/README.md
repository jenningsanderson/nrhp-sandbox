---
nrhp_ref: '75001586'
nrhp_refs_all:
- '75001586'
name: Monteith,Thomas and Walter,House
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 518 W. 2nd Ave.
gers_id: abe53cc7-fd63-479d-88ff-148c05a54de8
status: finished
publishable: true
held_reason: null
lon: -123.11030843636364
lat: 44.6358075
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001586
  review: pipeline/manual-review/75001586-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/75001586.py
model_file: models/oregon/linn/models-by-gers/abe53cc7-fd63-479d-88ff-148c05a54de8.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.11030843636364
  lat: 44.6358075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000e11170630ec75ec0cc79c6be64514640864a6df310c75ec06281542f64514640c2aad5b210c75ec0b06c8bd76151464063d6e65a0fc75ec06f07342262514640935a83520fc75ec0f22d07d5615146401c2785790fc75ec021b2a3cc615146403a6e426b0fc75ec01cf56b4661514640e641d5430fc75ec0ec70cf4e61514640e0f7ca170fc75ec09f7d9bb45f514640cf3351df0dc75ec0b71b8ef85f514640e11170630ec75ec0cc79c6be64514640
  bbox:
  - -123.1104096
  - 44.6357332
  - -123.1102217
  - 44.635887
  index_anchor_offset_m: 3.62
---

# 75001586 — Monteith,Thomas and Walter,House

518 W. 2nd Ave., Albany, Linn County, Oregon.

Status **finished**. GERS `abe53cc7-fd63-479d-88ff-148c05a54de8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001586.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
