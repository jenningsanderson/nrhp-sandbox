---
nrhp_ref: '96001605'
nrhp_refs_all:
- '96001605'
name: Thorn House
state: montana
county: Mineral
county_slug: mineral
city: Alberton
address: 140 2nd St.
gers_id: 85063c86-5e6e-4e97-9aad-1f891d317a7d
status: finished
publishable: true
held_reason: null
lon: -114.48267330000002
lat: 47.0050284
eave_height_m: 3.5
total_height_m: 6.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001605
  review: pipeline/manual-review/96001605-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 18.3x8.2m rectangle fits porch+house+rear-addition length and gable-front
    width; front SE per photo caption (view looking northwest).
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96001605.py
model_file: models/montana/mineral/models-by-gers/85063c86-5e6e-4e97-9aad-1f891d317a7d.gltf
index: models/montana/mineral/index.yaml
anchor:
  lon: -114.48267330000002
  lat: 47.0050284
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000033a7cb62e29e5cc0a63627e5a4804740a2afc513e69e5cc0937d46d8a6804740965d30b8e69e5cc06a1e7695a480474027553607e39e5cc07dd756a2a280474033a7cb62e29e5cc0a63627e5a4804740
  bbox:
  - -114.482832
  - 47.0049632
  - -114.4825675
  - 47.0050917
  index_anchor_offset_m: 15.41
---

# 96001605 — Thorn House

140 2nd St., Alberton, Mineral County, Montana.

Status **finished**. GERS `85063c86-5e6e-4e97-9aad-1f891d317a7d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001605.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 18.3x8.2m rectangle fits porch+house+rear-addition length and gable-front width; front SE per photo caption (view looking northwest).

## Gaps

- Historic open shed at rear is separate contributing building, not in matched footprint, not modelled; rafter tails simplified, transom lights as plain bands; 2 of 6 photo pages unreadable (BAD PAGE); chimney not in text, small stack in photo - inferred

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
