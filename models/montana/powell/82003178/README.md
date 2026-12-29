---
nrhp_ref: '82003178'
nrhp_refs_all:
- '82003178'
name: Trask Hall
state: montana
county: Powell
county_slug: powell
city: Deer Lodge
address: 703 5th Ave.
gers_id: 945bd021-f6f6-4340-82a7-98951cbbb04c
status: held
publishable: false
held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held
  from manifest/map pending rematch (see gaps/independentReview).'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003178.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003178.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003178
  review: pipeline/manual-review/82003178-REVIEW.md
quality:
  verdict: held
  held_reason: 'Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but
    held from manifest/map pending rematch (see gaps/independentReview).'
  iterations: 3
  confidence: null
  provisional: null
  footprint_mismatch: 'True'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/82003178.py
model_file: models/montana/powell/models-by-gers/945bd021-f6f6-4340-82a7-98951cbbb04c.gltf
index: models/montana/powell/index.yaml
---

# 82003178 — Trask Hall

703 5th Ave., Deer Lodge, Powell County, Montana.

Status **held** — held: Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held from manifest/map pending rematch (see gaps/independentReview).. GERS `945bd021-f6f6-4340-82a7-98951cbbb04c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003178.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

True

## Gaps

- FOOTPRINT MISMATCH: polygon 524m2 / 28.3x21.6m vs nomination central block 55'6"x24'8" + south wing 35'6"x28'8" (~220m2)
- bay counts scaled to oversized footprint, not nomination 6x3 / 3x3
- corbelling simplified to trim band

## Judge / review summary

_No judge/review summary recorded in index.yaml; see `pipeline/manual-review/82003178-REVIEW.md`._
