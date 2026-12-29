---
nrhp_ref: '82003169'
nrhp_refs_all:
- '82003169'
name: Ruby Theatre
state: montana
county: Gallatin
county_slug: gallatin
city: Three Forks
address: 212 Main St.
gers_id: 2d2447d3-1a3e-441b-b62e-93fe905d99b4
status: finished
publishable: true
held_reason: null
lon: -111.55246656799994
lat: 45.893025127000044
eave_height_m: 8.2
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003169
  review: pipeline/manual-review/82003169-REVIEW.md
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: L-shaped 468m2 polygon; composed sub-blocks fill envelope, sub-block split inferred
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003169.py
model_file: models/montana/gallatin/models-by-gers/2d2447d3-1a3e-441b-b62e-93fe905d99b4.gltf
index: models/montana/gallatin/index.yaml
---

# 82003169 — Ruby Theatre

212 Main St., Three Forks, Gallatin County, Montana.

Status **finished**. GERS `2d2447d3-1a3e-441b-b62e-93fe905d99b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003169.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

L-shaped 468m2 polygon; composed sub-blocks fill envelope, sub-block split inferred

## Gaps

- Footprint L-shape interpreted as front block+auditorium strip+SE block; interior trusses not modeled
- Lettering not modeled, panel only; palette red/buff brick from text

## Judge / review summary

independentReview: recorded (separate agent)
