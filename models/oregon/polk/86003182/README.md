---
nrhp_ref: '86003182'
nrhp_refs_all:
- '86003182'
name: Independence National Bank
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 302 S. Main St.
gers_id: 4c1f039d-c6c3-4620-957e-0ab00556600a
status: finished
publishable: true
held_reason: null
lon: -123.18485592857142
lat: 44.85099331428571
eave_height_m: 8.2
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003182
  review: pipeline/manual-review/86003182-REVIEW.md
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
source_script: pipeline/manual/86003182.py
model_file: models/oregon/polk/models-by-gers/4c1f039d-c6c3-4620-957e-0ab00556600a.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.18485592857142
  lat: 44.85099331428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000da9da4afd6cb5ec07ffc00ffef6c4640a4fd0fb0d6cb5ec081368309ed6c464028ffa4ebd3cb5ec057b7d507ed6c4640bdbe7becd3cb5ec011a1b6b2e96c4640a07df66dd2cb5ec07de1dfb1e96c464077fe486cd2cb5ec0567d53fdef6c4640da9da4afd6cb5ec07ffc00ffef6c4640
  bbox:
  - -123.1849785
  - 44.8508818
  - -123.1847182
  - 44.8510741
  index_anchor_offset_m: 9.87
---

# 86003182 — Independence National Bank

302 S. Main St., Independence, Polk County, Oregon.

Status **finished**. GERS `4c1f039d-c6c3-4620-957e-0ab00556600a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003182.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)
