---
nrhp_ref: '82003729'
nrhp_refs_all:
- '82003729'
name: Kienlen-Harbeck Building
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 147 SW G St.
gers_id: f6e93704-2a0b-4331-8241-5301edce235f
status: finished
publishable: true
held_reason: null
lon: -123.32838832
lat: 42.4390568
eave_height_m: 7.6
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003729.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003729.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003729
  review: pipeline/manual-review/82003729-REVIEW.md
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
source_script: pipeline/manual/82003729.py
model_file: models/oregon/josephine/models-by-gers/f6e93704-2a0b-4331-8241-5301edce235f.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32838832
  lat: 42.4390568
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000009ee51eb704d55ec04d9b16612f384540111d024702d55ec037ca558737384540b7e56db603d55ec07ed23f773838454044ae8a2606d55ec0ffe32950303845409ee51eb704d55ec04d9b16612f384540
  bbox:
  - -123.3285004
  - 42.4389459
  - -123.328264
  - 42.4392232
  index_anchor_offset_m: 3.1
---

# 82003729 — Kienlen-Harbeck Building

147 SW G St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `f6e93704-2a0b-4331-8241-5301edce235f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003729.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cast-iron front ornament schematic; tower dome approximated pyramidal
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
