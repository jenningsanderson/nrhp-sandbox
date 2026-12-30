---
nrhp_ref: '86001391'
nrhp_refs_all:
- '86001391'
name: Young, Andrew, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 3720 Duane Ave.
gers_id: 66aa2a8a-3698-4287-85c7-4980aa901f91
status: finished
publishable: true
held_reason: null
lon: -123.80082222000001
lat: 46.19272476
eave_height_m: 3.9
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001391
  review: pipeline/manual-review/86001391-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86001391.py
model_file: models/oregon/clatsop/models-by-gers/66aa2a8a-3698-4287-85c7-4980aa901f91.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.80082222000001
  lat: 46.19272476
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e5f7ec6f3ff35ec0d2e4620cac1847408570164042f35ec07e9e5099ac184740c68db68542f35ec0fcb1fff0a918474027158db53ff35ec0bb383b63a9184740e5f7ec6f3ff35ec0d2e4620cac184740
  bbox:
  - -123.8009352
  - 46.1926693
  - -123.8007469
  - 46.1927673
  index_anchor_offset_m: 1.61
---

# 86001391 — Young, Andrew, House

3720 Duane Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `66aa2a8a-3698-4287-85c7-4980aa901f91`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001391.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
