---
nrhp_ref: '97000903'
nrhp_refs_all:
- '97000903'
name: Koontz, James H. and Cynthia, House
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 210 N. Dupont St.
gers_id: 8369d326-f48f-49fd-a6ae-868b68ad4791
status: finished
publishable: true
held_reason: null
lon: -119.1967245
lat: 45.74469526
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000903.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000903.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000903
  review: pipeline/manual-review/97000903-REVIEW.md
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
source_script: pipeline/manual/97000903.py
model_file: models/oregon/umatilla/models-by-gers/8369d326-f48f-49fd-a6ae-868b68ad4791.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -119.1967245
  lat: 45.74469526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000366d6bb095cc5dc0cf5a1b7453df46405e98f15b99cc5dc0f9abb65153df4640b27f434d99cc5dc060f3604150df46408a54bda195cc5dc036a2c56350df4640366d6bb095cc5dc0cf5a1b7453df4640
  bbox:
  - -119.1968603
  - 45.7446367
  - -119.1966328
  - 45.7447343
  index_anchor_offset_m: 2.03
---

# 97000903 — Koontz, James H. and Cynthia, House

210 N. Dupont St., Echo, Umatilla County, Oregon.

Status **finished**. GERS `8369d326-f48f-49fd-a6ae-868b68ad4791`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000903.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
