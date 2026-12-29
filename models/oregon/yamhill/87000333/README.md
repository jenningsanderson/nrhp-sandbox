---
nrhp_ref: '87000333'
nrhp_refs_all:
- '87000333'
name: Cain House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 208 Alder St.
gers_id: afeaa9cc-799f-4de0-9c18-d487d44d3f68
status: held
publishable: false
held_reason: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent
  mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.
lon: -123.0739913
lat: 45.2201952
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000333
  review: pipeline/manual-review/87000333-REVIEW.md
quality:
  verdict: held
  held_reason: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent
    mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 207m2/12-19m edges vs nomination 26x32ft
    (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/87000333.py
model_file: models/oregon/yamhill/models-by-gers/afeaa9cc-799f-4de0-9c18-d487d44d3f68.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000333 — Cain House

208 Alder St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture ML footprint afeaa9cc 207m2 vs 26x32ft T-plan house (77m2) merges adjacent mass; exact address identity but footprint-fit 1.5/5, held pending split/redraw.. GERS `afeaa9cc-799f-4de0-9c18-d487d44d3f68`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000333.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 207m2/12-19m edges vs nomination 26x32ft (7.9x9.8m,77m2) 1st house; oversize/merges adjacent mass, needs rematch | Verdict: held
