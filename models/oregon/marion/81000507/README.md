---
nrhp_ref: '81000507'
nrhp_refs_all:
- '81000507'
name: Harding, Benjamin F., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1043 High St., SE
gers_id: 25befd04-f2af-4a4e-b1d0-8fd6e615d27a
status: finished
publishable: true
held_reason: null
lon: -123.04135144
lat: 44.930753440000004
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000507
  review: pipeline/manual-review/81000507-REVIEW.md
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
source_script: pipeline/manual/81000507.py
model_file: models/oregon/marion/models-by-gers/25befd04-f2af-4a4e-b1d0-8fd6e615d27a.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04135144
  lat: 44.930753440000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002f62e98da4c25ec08896e1e4237746401c1c36dba6c25ec00b47eb0324774640877368eca6c25ec0a1ca7a7b217746409ab91b9fa4c25ec08a5a9a5b217746402f62e98da4c25ec08896e1e423774640
  bbox:
  - -123.0414382
  - 44.9307055
  - -123.0412936
  - 44.9307866
  index_anchor_offset_m: 1.4
---

# 81000507 — Harding, Benjamin F., House

1043 High St., SE, Salem, Marion County, Oregon.

Status **finished**. GERS `25befd04-f2af-4a4e-b1d0-8fd6e615d27a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000507.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
