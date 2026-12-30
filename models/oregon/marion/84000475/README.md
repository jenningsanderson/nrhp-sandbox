---
nrhp_ref: '84000475'
nrhp_refs_all:
- '84000475'
name: Stratton, C. C., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1599 State St.
gers_id: b13bbeb3-719a-47fa-8ef6-095717cd875e
status: finished
publishable: true
held_reason: null
lon: -123.02143679999999
lat: 44.935862400000005
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000475
  review: pipeline/manual-review/84000475-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84000475.py
model_file: models/oregon/marion/models-by-gers/b13bbeb3-719a-47fa-8ef6-095717cd875e.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.02143679999999
  lat: 44.935862400000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000dbf7a8bf5ec15ec01172deffc77746400002d6aa5dc15ec0b58afed0cc7746402861a6ed5fc15ec0f0880ad5cd7746400457790261c15ec01cec4d0cc9774640dbf7a8bf5ec15ec01172deffc7774640
  bbox:
  - -123.021546
  - 44.935791
  - -123.021342
  - 44.935969
  index_anchor_offset_m: 2.08
---

# 84000475 — Stratton, C. C., House

1599 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `b13bbeb3-719a-47fa-8ef6-095717cd875e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000475.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
