---
nrhp_ref: '06000727'
nrhp_refs_all:
- '06000727'
name: Wilder Apartments
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 259 E. 13th Ave.
gers_id: 4c22d2b4-4626-44a4-9e32-24f8b83b50eb
status: finished
publishable: true
held_reason: null
lon: -123.08882312
lat: 44.045782759999994
eave_height_m: 10.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000727
  review: pipeline/manual-review/06000727-REVIEW.md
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
source_script: pipeline/manual/06000727.py
model_file: models/oregon/lane/models-by-gers/4c22d2b4-4626-44a4-9e32-24f8b83b50eb.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08882312
  lat: 44.045782759999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001286014baec55ec0cf1841bedf054640ed478ac8b0c55ec0e75a0fbadf0546407ceb68c1b0c55ec06281afe8d6054640a129e043aec55ec04b3fe1ecd60546401286014baec55ec0cf1841bedf054640
  bbox:
  - -123.088915
  - 44.045621
  - -123.0887613
  - 44.0458906
  index_anchor_offset_m: 3.22
---

# 06000727 — Wilder Apartments

259 E. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `4c22d2b4-4626-44a4-9e32-24f8b83b50eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000727.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
