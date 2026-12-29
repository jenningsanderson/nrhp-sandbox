---
nrhp_ref: '87000408'
nrhp_refs_all:
- '87000408'
name: Stuart, Dr., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 103 Ferry St.
gers_id: 9c27efbc-2ff9-427e-8c2d-5f0d40835cb3
status: held
publishable: false
held_reason: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings;
  footprint-fit 1.5/5, held pending split/redraw.
lon: -123.0731612
lat: 45.2216848
eave_height_m: 6.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000408
  review: pipeline/manual-review/87000408-REVIEW.md
quality:
  verdict: held
  held_reason: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings;
    footprint-fit 1.5/5, held pending split/redraw.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/87000408.py
model_file: models/oregon/yamhill/models-by-gers/9c27efbc-2ff9-427e-8c2d-5f0d40835cb3.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000408 — Stuart, Dr., House

103 Ferry St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture ML footprint 9c27efbc 179m2 vs 25x34ft L-plan house (79m2) merges additions/outbuildings; footprint-fit 1.5/5, held pending split/redraw.. GERS `9c27efbc-2ff9-427e-8c2d-5f0d40835cb3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000408.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 179m2 bbox19x18m vs nomination 25x34ft (79m2) L-plan house; merges additions/outbuildings, needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held
