---
nrhp_ref: '82003734'
nrhp_refs_all:
- '82003734'
name: Quackenbush Hardware Store
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 160 E. Broadway
gers_id: 637b8976-752b-4ceb-b407-263cbece3058
status: finished
publishable: true
held_reason: null
lon: -123.0902866
lat: 44.049562522222224
eave_height_m: 6.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003734.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003734.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003734
  review: pipeline/manual-review/82003734-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: columned porch replaced by striped awning slab + display
    windows per photo, azimuth to north storefront'
sculpt: sculpt.py
source_script: pipeline/manual/82003734.py
model_file: models/oregon/lane/models-by-gers/637b8976-752b-4ceb-b407-263cbece3058.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0902866
  lat: 44.049562522222224
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000be90c481c6c55ec01c34aac25506464071242b1ac6c55ec08774d3c155064640ca277513c6c55ec0284701a26006464010278b56c9c55ec052c6aea3600646408da4935bc9c55ec01c34aac255064640f977c773c7c55ec01c34aac255064640f977c773c7c55ec093f47a415506464089f02f82c6c55ec093f47a4155064640be90c481c6c55ec01c34aac255064640
  bbox:
  - -123.0904149
  - 44.0494768
  - -123.0902146
  - 44.0498242
  index_anchor_offset_m: 10.81
---

# 82003734 — Quackenbush Hardware Store

160 E. Broadway, Eugene, Lane County, Oregon.

Status **finished**. GERS `637b8976-752b-4ceb-b407-263cbece3058`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003734.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: columned porch replaced by striped awning slab + display windows per photo, azimuth to north storefront
