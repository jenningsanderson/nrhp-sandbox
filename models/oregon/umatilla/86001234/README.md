---
nrhp_ref: '86001234'
nrhp_refs_all:
- '86001234'
name: Frazier, Williams, Farmstead
state: oregon
county: Umatilla
county_slug: umatilla
city: Milton-Freewater
address: 1403 Chestnut St.
gers_id: 086bb6f6-eb11-4412-bd77-9a711fa5b226
status: finished
publishable: true
held_reason: null
lon: -118.37846529999999
lat: 45.92333046
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001234.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001234.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001234
  review: pipeline/manual-review/86001234-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: front corrected to west-facing short facade (twin slanted
    bays + pedimented porch in photo), bays narrowed, spurious front gablet removed (hipped roof), azimuth
    to front'
sculpt: sculpt.py
source_script: pipeline/manual/86001234.py
model_file: models/oregon/umatilla/models-by-gers/086bb6f6-eb11-4412-bd77-9a711fa5b226.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.37846529999999
  lat: 45.92333046
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000035a7dc8e3a985dc09475ee2c30f64640e366028f39985dc019d643ea2cf6464085e0021a36985dc0a10f3bf82ef64640d820dd1937985dc087ef0e3a32f6464035a7dc8e3a985dc09475ee2c30f64640
  bbox:
  - -118.3785741
  - 45.9232457
  - -118.3783021
  - 45.9234078
  index_anchor_offset_m: 2.14
---

# 86001234 — Frazier, Williams, Farmstead

1403 Chestnut St., Milton-Freewater, Umatilla County, Oregon.

Status **finished**. GERS `086bb6f6-eb11-4412-bd77-9a711fa5b226`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001234.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: front corrected to west-facing short facade (twin slanted bays + pedimented porch in photo), bays narrowed, spurious front gablet removed (hipped roof), azimuth to front
