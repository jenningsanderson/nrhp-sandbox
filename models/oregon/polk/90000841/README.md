---
nrhp_ref: '90000841'
nrhp_refs_all:
- '90000841'
name: West Salem City Hall, Old
state: oregon
county: Polk
county_slug: polk
city: Salem
address: 1320 Edgewater St. NW.
gers_id: 63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd
status: finished
publishable: true
held_reason: null
lon: -123.06037826666667
lat: 44.93949826666667
eave_height_m: 7.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000841.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000841.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000841
  review: pipeline/manual-review/90000841-REVIEW.md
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
source_script: pipeline/manual/90000841.py
model_file: models/oregon/polk/models-by-gers/63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.06037826666667
  lat: 44.93949826666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000004ed36707dcc35ec0fca6b0524178464024c7e75fdcc35ec0790a140c427846402557563fdbc35ec05500e720437846407880272ddcc35ec018c858124578464004711e4ee0c35ec05c81d71d41784640768bc058dfc35ec08c81751c3f784640dcfa44f9ddc35ec04459ae6d407846407763e6a7ddc35ec03f6e64c33f7846404ed36707dcc35ec0fca6b05241784640
  bbox:
  - -123.0605655
  - 44.939426
  - -123.0602568
  - 44.9396079
  index_anchor_offset_m: 3.75
---

# 90000841 — West Salem City Hall, Old

1320 Edgewater St. NW., Salem, Polk County, Oregon.

Status **finished**. GERS `63bb41fe-ab25-4bda-b1aa-e6f3d5d400cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000841.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
