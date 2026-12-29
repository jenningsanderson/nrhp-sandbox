---
nrhp_ref: '87000383'
nrhp_refs_all:
- '87000383'
name: Londershausen House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 402 Main St.
gers_id: dc3a7c6d-95c8-41d3-a17e-d8337efc027a
status: finished
publishable: true
held_reason: null
lon: -123.0777904
lat: 45.2204381
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000383
  review: pipeline/manual-review/87000383-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000383.py
model_file: models/oregon/yamhill/models-by-gers/dc3a7c6d-95c8-41d3-a17e-d8337efc027a.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000383 — Londershausen House

402 Main St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `dc3a7c6d-95c8-41d3-a17e-d8337efc027a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000383.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Footprint 190m2 rotated square vs 34x36ft (114m2) house; includes porch/adjacent extent, modelled on footprint
- Unseen elevations undocumented

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)
