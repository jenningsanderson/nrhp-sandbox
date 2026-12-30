---
nrhp_ref: '91000804'
nrhp_refs_all:
- '91000804'
name: Lewisburg Hall and Warehouse Company Building
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 6000 NE. Elliott Cir.
gers_id: 3f814b43-1afb-4fa8-bd59-7b9730c7d00e
status: finished
publishable: true
held_reason: null
lon: -123.24038854
lat: 44.63162852000001
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000804
  review: pipeline/manual-review/91000804-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/91000804.py
model_file: models/oregon/benton/models-by-gers/3f814b43-1afb-4fa8-bd59-7b9730c7d00e.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.24038854
  lat: 44.63162852000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000aac65c6361cf5ec0b4113e4adb50464050a335ab63cf5ec019d7aebfdb504640505b7e3b64cf5ec021acc612d6504640aa7ea5f361cf5ec0bce6559dd5504640aac65c6361cf5ec0b4113e4adb504640
  bbox:
  - -123.2404927
  - 44.631519
  - -123.2403191
  - 44.6317062
  index_anchor_offset_m: 2.23
---

# 91000804 — Lewisburg Hall and Warehouse Company Building

6000 NE. Elliott Cir., Corvallis, Benton County, Oregon.

Status **finished**. GERS `3f814b43-1afb-4fa8-bd59-7b9730c7d00e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000804.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
