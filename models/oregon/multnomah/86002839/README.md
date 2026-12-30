---
nrhp_ref: '86002839'
nrhp_refs_all:
- '86002839'
name: Wells Fargo Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 309 S.W. Sixth Ave.
gers_id: b0311ee2-fdc4-441d-9dc3-af617baf1bcb
status: finished
publishable: true
held_reason: null
lon: -122.67760729999999
lat: 45.521625416666666
eave_height_m: 47.8
total_height_m: 49.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002839.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002839.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002839
  review: pipeline/manual-review/86002839-REVIEW.md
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
source_script: pipeline/manual/86002839.py
model_file: models/oregon/multnomah/models-by-gers/b0311ee2-fdc4-441d-9dc3-af617baf1bcb.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67760729999999
  lat: 45.521625416666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000007c03dda85fab5ec09e680d94cac24640bcd28d0b62ab5ec07fcae7cbc1c246406b0080ad5cab5ec05db8bdeebec246407e40fbec5bab5ec06f6b6688bec246403d714a8a59ab5ec0f949b54fc7c246407c03dda85fab5ec09e680d94cac24640
  bbox:
  - -122.6778592
  - 45.5214396
  - -122.6773401
  - 45.5218072
  index_anchor_offset_m: 0.64
---

# 86002839 — Wells Fargo Building

309 S.W. Sixth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b0311ee2-fdc4-441d-9dc3-af617baf1bcb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002839.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
