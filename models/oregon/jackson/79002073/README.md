---
nrhp_ref: '79002073'
nrhp_refs_all:
- '79002073'
name: U.S. Post Office and Courthouse
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 310 W. 6th St.
gers_id: 9024fde2-50df-4049-a1dd-cf7f1b136ed4
status: finished
publishable: true
held_reason: null
lon: -122.87719514
lat: 42.32554226
eave_height_m: 13.2
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002073.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002073.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002073
  review: pipeline/manual-review/79002073-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: entry arch narrowed, string courses retained, azimuth
    to 7-bay front'
sculpt: sculpt.py
source_script: pipeline/manual/79002073.py
model_file: models/oregon/jackson/models-by-gers/9024fde2-50df-4049-a1dd-cf7f1b136ed4.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87719514
  lat: 42.32554226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000945ba49a23b85ec0e1293f04b0294540a413aeec27b85ec03135536bab2945404188bf8124b85ec04776a565a429454031d0b52f20b85ec0f76a91fea8294540945ba49a23b85ec0e1293f04b0294540
  bbox:
  - -122.8774368
  - 42.3253295
  - -122.8769645
  - 42.3256841
  index_anchor_offset_m: 3.95
---

# 79002073 — U.S. Post Office and Courthouse

310 W. 6th St., Medford, Jackson County, Oregon.

Status **finished**. GERS `9024fde2-50df-4049-a1dd-cf7f1b136ed4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002073.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: entry arch narrowed, string courses retained, azimuth to 7-bay front
