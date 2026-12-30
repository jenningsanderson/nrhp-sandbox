---
nrhp_ref: '90001598'
nrhp_refs_all:
- '90001598'
name: IOOF--Paris Fair Building
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 315 Oak St.
gers_id: 65597458-d09e-40e8-b656-126bdbf619bf
status: finished
publishable: true
held_reason: null
lon: -121.51411315
lat: 45.708618449999996
eave_height_m: 11.2
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001598.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001598.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001598
  review: pipeline/manual-review/90001598-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90001598.py
model_file: models/oregon/hood_river/models-by-gers/65597458-d09e-40e8-b656-126bdbf619bf.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51411315
  lat: 45.708618449999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b403ae2be6605ec00a5bfd22b2da464007ebff1ce6605ec09bcea9bfb9da4640898f9955e9605ec0bf4868cbb9da46401245926ae9605ec0f9991f24b0da464049c3842ce6605ec06adf3719b0da4640b403ae2be6605ec00a5bfd22b2da4640
  bbox:
  - -121.5142466
  - 45.7084991
  - -121.514045
  - 45.708795
  index_anchor_offset_m: 6.98
---

# 90001598 — IOOF--Paris Fair Building

315 Oak St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `65597458-d09e-40e8-b656-126bdbf619bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001598.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
