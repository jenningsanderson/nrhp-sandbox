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
lon: -111.55285399230769
lat: 45.89327276153846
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
  quality_note: Independent review recorded in judge_summary but no verdict or rubric scores; sculpting
    package verdict UNJUDGED (no JUDGE.md). Status field is separate.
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
anchor:
  lon: -111.55285399230769
  lat: 45.89327276153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000d00000005e7e7e15fe35bc0c34a051555f24640f9c500e45fe35bc020eba9d557f2464059c0046e5de35bc074e904d957f24640833fb26f5de35bc0cccc71135af24640cca7d8e264e35bc03d128a085af24640a3282be164e35bc08c2bd3d457f246408086922463e35bc04a6a57d757f24640ebc6bb2363e35bc05732b6c656f2464014e40c6a64e35bc098f331c456f2464056a5886764e35bc0ab6a93d453f2464044b3fc0a63e35bc06aa917d753f24640d972d30b63e35bc046cdfc0f55f2464005e7e7e15fe35bc0c34a051555f24640
  bbox:
  - -111.5530326
  - 45.8931833
  - -111.5525775
  - 45.8933739
  index_anchor_offset_m: 40.62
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
