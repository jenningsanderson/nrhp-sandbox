---
nrhp_ref: 09000060
nrhp_refs_all:
- 09000060
name: Whiteside Theatre
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 361 SW Madison Ave.
gers_id: c394f3f2-5c9b-4c38-8901-acc71dd201de
status: finished
publishable: true
held_reason: null
lon: -123.262054
lat: 44.5638552
eave_height_m: 10.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000060
  review: pipeline/manual-review/09000060-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/09000060.py
model_file: models/oregon/benton/models-by-gers/c394f3f2-5c9b-4c38-8901-acc71dd201de.gltf
index: models/oregon/benton/index.yaml
---

# 09000060 — Whiteside Theatre

361 SW Madison Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `c394f3f2-5c9b-4c38-8901-acc71dd201de`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000060.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photos not digitized (.bad placeholder) - ornament simplified, heights estimated (auditorium 12.2m, front cornice 10.6m); independent review moved blade centre->SW corner, widened marquee to span front, added box office/central arch frame/fire escape, basket panels buff not teal
- Render1/2 iteration recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)
