---
nrhp_ref: '03001476'
nrhp_refs_all:
- '03001476'
name: Portland Buddhist Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 312 NW Tenth Ave.
gers_id: 8a7e2650-518f-4efd-9981-5c6a1d7eba47
status: finished
publishable: true
held_reason: null
lon: -122.6809776
lat: 45.5254162
eave_height_m: 12.3
total_height_m: 12.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001476.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001476.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001476
  review: pipeline/manual-review/03001476-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/03001476.py`,
    renders render1/render2/render3. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/03001476.py
model_file: models/oregon/multnomah/models-by-gers/8a7e2650-518f-4efd-9981-5c6a1d7eba47.gltf
index: models/oregon/multnomah/index.yaml
---

# 03001476 — Portland Buddhist Church

312 NW Tenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8a7e2650-518f-4efd-9981-5c6a1d7eba47`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001476.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- East lightwell is a recess in text; footprint is rectangle so modelled as shaded recess panel, not cut
- Footprint 16.2m E-W vs text 50ft/15.2m - close, retained as rooted
- Window sash replacements (text) not distinguished

## Judge / review summary

Review verdicts: Verdict: publishable (not held). Script `pipeline/manual/03001476.py`, renders render1/render2/render3. independentReview: recorded (separate agent)
