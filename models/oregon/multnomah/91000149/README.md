---
nrhp_ref: '91000149'
nrhp_refs_all:
- '91000149'
name: Prager--Lombard House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2032 NW. Everett St.
gers_id: 3ccbffba-5ebe-409a-89df-0304052f3231
status: finished
publishable: true
held_reason: null
lon: -122.6931248642857
lat: 45.524735292857144
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000149
  review: pipeline/manual-review/91000149-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/91000149.py
model_file: models/oregon/multnomah/models-by-gers/3ccbffba-5ebe-409a-89df-0304052f3231.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6931248642857
  lat: 45.524735292857144
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e0000005992f2495dac5ec06dc669882ac346406585c7235dac5ec04a1e99582ac34640188c5b165dac5ec0da6e27b627c3464044030c2659ac5ec098dbbddc27c34640431a153859ac5ec0de4d017a2bc3464084903d8c5aac5ec025146c6d2bc34640c651b9895aac5ec0a90c2dfc2ac34640f487669e5cac5ec0205734e72ac34640773870bd5cac5ec0e4f6cb272bc34640000572e45cac5ec0556af6402bc3464024ad42145dac5ec03d2828452bc34640d0f302475dac5ec0023e89192bc3464071ebc9575dac5ec043a3e0ce2ac346405992f2495dac5ec06dc669882ac34640
  bbox:
  - -122.6931972
  - 45.5246494
  - -122.6929412
  - 45.5247643
  index_anchor_offset_m: 6.8
---

# 91000149 — Prager--Lombard House

2032 NW. Everett St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3ccbffba-5ebe-409a-89df-0304052f3231`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000149.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
