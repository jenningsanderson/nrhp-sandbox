---
nrhp_ref: '00001021'
nrhp_refs_all:
- '00001021'
name: Meier & Frank Warehouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1438 NW Irving St.
gers_id: a34016e5-0f68-4a62-8356-523605897353
status: finished
publishable: true
held_reason: null
lon: -122.6857796909091
lat: 45.52740837272727
eave_height_m: 26.0
total_height_m: 26.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001021
  review: pipeline/manual-review/00001021-REVIEW.md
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
source_script: pipeline/manual/00001021.py
model_file: models/oregon/multnomah/models-by-gers/a34016e5-0f68-4a62-8356-523605897353.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6857796909091
  lat: 45.52740837272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000002cde23f6e4ab5ec0bb0f9b2386c34640221d797bebab5ec0c7eb66eb85c34640cff00b54ebab5ec06d63a2f77cc34640f715b545e3ab5ec019c16b3c7dc346404befd1d1e0ab5ec0a27664517dc34640dc9b8477deab5ec0966c86657dc346402fc8f19edeab5ec038e9c77086c346402789809ee1ab5ec032b6c65686c3464033935e8ae1ab5ec0d5bf35c181c34640cca7d8e2e4ab5ec0114eb0a481c346402cde23f6e4ab5ec0bb0f9b2386c34640
  bbox:
  - -122.6862477
  - 45.5272512
  - -122.6854533
  - 45.5275403
  index_anchor_offset_m: 20.68
---

# 00001021 — Meier & Frank Warehouse

1438 NW Irving St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a34016e5-0f68-4a62-8356-523605897353`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001021.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
