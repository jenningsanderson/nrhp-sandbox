---
nrhp_ref: '100003055'
nrhp_refs_all:
- '100003055'
name: Cameo Theatre
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 304 E 1st St.
gers_id: c779e4a8-3dc4-456a-b3d2-e06291ed291e
status: finished
publishable: true
held_reason: null
lon: -122.9767439
lat: 45.3001076
eave_height_m: 8.4
total_height_m: 10.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003055
  review: pipeline/manual-review/100003055-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: Footprint 15.7m north edge vs text facade 50ft5in (15.4m); depth 31m auditorium
    volume. Fit good.
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100003055.py
model_file: models/oregon/yamhill/models-by-gers/c779e4a8-3dc4-456a-b3d2-e06291ed291e.gltf
index: models/oregon/yamhill/index.yaml
---

# 100003055 — Cameo Theatre

304 E 1st St., Newberg, Yamhill County, Oregon.

Status **finished**. GERS `c779e4a8-3dc4-456a-b3d2-e06291ed291e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003055.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 15.7m north edge vs text facade 50ft5in (15.4m); depth 31m auditorium volume. Fit good.

## Gaps

- Sign lettering/medallion portrait not modelled (no textures); marquee trapezoid simplified to slab; height inferred from 2.5 stories (no Overture height)

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)
