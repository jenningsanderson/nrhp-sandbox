---
nrhp_ref: '14000482'
nrhp_refs_all:
- '14000482'
name: Woodlark Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 813-817 SW. Alder St.
gers_id: a06bc78b-e0a2-49d1-93f3-b2bbecb53501
status: finished
publishable: true
held_reason: null
lon: -122.68046844999999
lat: 45.520567883333335
eave_height_m: 36.8
total_height_m: 38.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000482.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000482.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000482
  review: pipeline/manual-review/14000482-REVIEW.md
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
source_script: pipeline/manual/14000482.py
model_file: models/oregon/multnomah/models-by-gers/a06bc78b-e0a2-49d1-93f3-b2bbecb53501.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68046844999999
  lat: 45.520567883333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000891d328a8aab5ec0e7ddfd96a5c246401dd198a48dab5ec03f092241a7c246400a8be5f18fab5ec0ea3d95d39ec24640ac014a438dab5ec0afb552639dc24640ac7713d78cab5ec0921271299dc24640891d328a8aab5ec0e7ddfd96a5c24640
  bbox:
  - -122.6806607
  - 45.5204212
  - -122.6803308
  - 45.5207292
  index_anchor_offset_m: 2.27
---

# 14000482 — Woodlark Building

813-817 SW. Alder St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a06bc78b-e0a2-49d1-93f3-b2bbecb53501`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000482.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
