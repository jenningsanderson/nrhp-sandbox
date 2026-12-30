---
nrhp_ref: '81000516'
nrhp_refs_all:
- '81000516'
name: Jacobs-Wilson House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6461 SE Thorburn St.
gers_id: d79fa79b-1d3e-4e8b-8e8d-684acb11f04b
status: finished
publishable: true
held_reason: null
lon: -122.59741477142857
lat: 45.52084872857143
eave_height_m: 6.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000516
  review: pipeline/manual-review/81000516-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000516.py
model_file: models/oregon/multnomah/models-by-gers/d79fa79b-1d3e-4e8b-8e8d-684acb11f04b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.59741477142857
  lat: 45.52084872857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e8209edb3aa65ec080684183a8c246401e650e933aa65ec00d3f9358adc24640ac02b5183ca65ec089eaad81adc24640581b63273ca65ec0ba5adda0acc24640c36c5dc53da65ec084ff63d7acc246404b5068fe3da65ec0627da8d9a8c24640e8209edb3aa65ec080684183a8c24640
  bbox:
  - -122.5975338
  - 45.5207676
  - -122.5973251
  - 45.52092
  index_anchor_offset_m: 1.92
---

# 81000516 — Jacobs-Wilson House

6461 SE Thorburn St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d79fa79b-1d3e-4e8b-8e8d-684acb11f04b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000516.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW; fine ornament represented by bands/blocks

## Judge / review summary

Review verdicts: Verdict: publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)
