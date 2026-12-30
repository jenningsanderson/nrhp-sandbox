---
nrhp_ref: '80003326'
nrhp_refs_all:
- '80003326'
name: McCredie, William, House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 2685 Old Stage Rd.
gers_id: 08e1e0f7-41bc-48ea-9b96-9173e7efb819
status: finished
publishable: true
held_reason: null
lon: -122.94558174444445
lat: 42.355969522222225
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003326
  review: pipeline/manual-review/80003326-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/80003326.py
model_file: models/oregon/jackson/models-by-gers/08e1e0f7-41bc-48ea-9b96-9173e7efb819.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.94558174444445
  lat: 42.355969522222225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000000480194284bc5ec0973cf94f922d4540fea83c7084bc5ec0a9030fc2922d4540f73e558586bc5ec02d301ae8902d4540c25fddc284bc5ec0839c418d8c2d4540e6c52ef683bc5ec0ac014a438d2d45406917789384bc5ec004ff5bc98e2d454010035dfb82bc5ec02d4abf33902d4540fe07fdf183bc5ec002d94697922d45400480194284bc5ec0973cf94f922d4540
  bbox:
  - -122.9457105
  - 42.3558518
  - -122.9454945
  - 42.3560412
  index_anchor_offset_m: 3.83
---

# 80003326 — McCredie, William, House

2685 Old Stage Rd., Central Point, Jackson County, Oregon.

Status **finished**. GERS `08e1e0f7-41bc-48ea-9b96-9173e7efb819`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003326.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch wrap simplified front only
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
