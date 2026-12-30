---
nrhp_ref: '81000709'
nrhp_refs_all:
- '81000709'
name: Rand, Ed, House
state: oregon
county: Baker
county_slug: baker
city: Baker
address: 1700 4th St.
gers_id: f835c8e7-3900-4770-bce4-1993d14acc43
status: finished
publishable: true
held_reason: null
lon: -117.83410312000001
lat: 44.77467868
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000709.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000709.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000709
  review: pipeline/manual-review/81000709-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000709.py
model_file: models/oregon/baker/models-by-gers/f835c8e7-3900-4770-bce4-1993d14acc43.gltf
index: models/oregon/baker/index.yaml
anchor:
  lon: -117.83410312000001
  lat: 44.77467868
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000da4d959460755dc0d40d147827634640a5ad009560755dc020cdfd7a2a634640dfb941fe63755dc0f64d50792a634640145ad6fd63755dc0aa8e667627634640da4d959460755dc0d40d147827634640
  bbox:
  - -117.8342281
  - 44.7746418
  - -117.8340198
  - 44.7747339
  index_anchor_offset_m: 1.93
---

# 81000709 — Rand, Ed, House

1700 4th St., Baker, Baker County, Oregon.

Status **finished**. GERS `f835c8e7-3900-4770-bce4-1993d14acc43`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000709.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Stone texture flat colour; dormer scale simplified
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
