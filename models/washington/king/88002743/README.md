---
nrhp_ref: '88002743'
nrhp_refs_all:
- '88002743'
name: Boeing, William E., House
state: washington
county: King
county_slug: king
city: Highlands
address: Huckleberry Ln.
gers_id: 6e278c58-bf12-4854-8b40-97a236286b39
status: finished
publishable: true
held_reason: null
lon: -122.3729426
lat: 47.74704979333333
eave_height_m: 8.7
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002743
  review: pipeline/manual-review/88002743-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/88002743.py
model_file: models/washington/king/models-by-gers/6e278c58-bf12-4854-8b40-97a236286b39.gltf
index: models/washington/king/index.yaml
anchor:
  lon: -122.3729426
  lat: 47.74704979333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:wa-2026-12-16.0/overture-washington-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000009186ae9fd9975ec0244ad63ca2df4740b2c0b22dde975ec05a773de2a1df4740f46a2519de975ec00d28e5ff9fdf47406a7e4633e0975ec0907ccad69fdf47401c9ce337e0975ec03d08a63fa0df474051c07630e2975ec07e9b0f19a0df474009e3022be2975ec0c6d743a09fdf47402cfb647be3975ec0c0a442869fdf474086d09c50e3975ec0fe58d29b9bdf4740f43faf2edd975ec04bdc74159cdf4740e219d93add975ec05051f52b9ddf474072c3efa6db975ec0d301ff4a9ddf474072daf8b8db975ec0d82ec8f19edf4740bad7497dd9975ec0a9d83d1e9fdf47409186ae9fd9975ec0244ad63ca2df4740
  bbox:
  - -122.3732594
  - 47.7469363
  - -122.3726495
  - 47.7471386
  index_anchor_offset_m: 0.0
---

# 88002743 — Boeing, William E., House

Huckleberry Ln., Highlands, King County, Washington.

Status **finished**. GERS `6e278c58-bf12-4854-8b40-97a236286b39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88002743.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage/gatehouse contributing but outside footprint, not modelled
- Overture height 7.0m ML low vs 2-story+hip; eave inferred
- North bluff elevation simplified

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer
