---
nrhp_ref: '87001346'
nrhp_refs_all:
- '87001346'
name: Oregon Caves Chateau
state: oregon
county: Josephine
county_slug: josephine
city: Oregon Caves National Monument
address: Off SR 46
gers_id: e24a691d-89cd-49f2-bf41-f77d40db07eb
status: finished
publishable: true
held_reason: null
lon: -123.4076281
lat: 42.09849
eave_height_m: 8.6
total_height_m: 15.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001346
  review: pipeline/manual-review/87001346-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001346.py
model_file: models/oregon/josephine/models-by-gers/e24a691d-89cd-49f2-bf41-f77d40db07eb.gltf
index: models/oregon/josephine/index.yaml
---

# 87001346 — Oregon Caves Chateau

Off SR 46, Oregon Caves National Monument, Josephine County, Oregon.

Status **finished**. GERS `e24a691d-89cd-49f2-bf41-f77d40db07eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001346.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Hillside level changes flattened to stone base; fire escape suggested, not detailed
- Render1: single roof slab, dormers buried - cross-gable masses added, dormers raised/enlarged

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)
