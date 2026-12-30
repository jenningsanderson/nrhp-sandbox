---
nrhp_ref: '87000362'
nrhp_refs_all:
- '87000362'
name: Copple, Simpson, House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 911 Montello Ave.
gers_id: d4769929-0272-475f-86b1-4522ae3b2aa3
status: finished
publishable: true
held_reason: null
lon: -121.520399
lat: 45.705198
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000362
  review: pipeline/manual-review/87000362-REVIEW.md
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
source_script: pipeline/manual/87000362.py
model_file: models/oregon/hood_river/models-by-gers/d4769929-0272-475f-86b1-4522ae3b2aa3.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.520399
  lat: 45.705198
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f015dd7a4d615ec0cc086f0f42da4640af264f594d615ec0ee42739d46da46406ce9d1544f615ec05fb69db646da4640c51a2e724f615ec00ef8fc3042da4640f015dd7a4d615ec0cc086f0f42da4640
  bbox:
  - -121.520474
  - 45.705141
  - -121.520346
  - 45.705283
  index_anchor_offset_m: 1.82
---

# 87000362 — Copple, Simpson, House

911 Montello Ave., Hood River, Hood River County, Oregon.

Status **finished**. GERS `d4769929-0272-475f-86b1-4522ae3b2aa3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000362.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
