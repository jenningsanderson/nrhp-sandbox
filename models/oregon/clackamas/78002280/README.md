---
nrhp_ref: '78002280'
nrhp_refs_all:
- '78002280'
name: Straight, Hiram A., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Park Place
address: 16000 S. Depot Lane
gers_id: 86ba9139-ca22-49d7-a53c-6d6d142dff27
status: finished
publishable: true
held_reason: null
lon: -122.58351843999999
lat: 45.37460648
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002280
  review: pipeline/manual-review/78002280-REVIEW.md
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
source_script: pipeline/manual/78002280.py
model_file: models/oregon/clackamas/models-by-gers/86ba9139-ca22-49d7-a53c-6d6d142dff27.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.58351843999999
  lat: 45.37460648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f1f3df8357a55ec06b515557f4af4640556efd4f59a55ec077e569aff4af464043a44ba459a55ec02b9c4940f1af4640a98999d857a55ec0200835e8f0af4640f1f3df8357a55ec06b515557f4af4640
  bbox:
  - -122.5835963
  - 45.3745394
  - -122.5834665
  - 45.3746547
  index_anchor_offset_m: 1.46
---

# 78002280 — Straight, Hiram A., House

16000 S. Depot Lane, Park Place, Clackamas County, Oregon.

Status **finished**. GERS `86ba9139-ca22-49d7-a53c-6d6d142dff27`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002280.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
