---
nrhp_ref: '84003087'
nrhp_refs_all:
- '84003087'
name: New Heathman Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 712 SW Salmon St.
gers_id: 500993a0-a62a-417d-9e4f-fdcb2bbf5d9d
status: finished
publishable: true
held_reason: null
lon: -122.6811507
lat: 45.5171333
eave_height_m: 31.0
total_height_m: 32.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003087
  review: pipeline/manual-review/84003087-REVIEW.md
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
source_script: pipeline/manual/84003087.py
model_file: models/oregon/multnomah/models-by-gers/500993a0-a62a-417d-9e4f-fdcb2bbf5d9d.gltf
index: models/oregon/multnomah/index.yaml
---

# 84003087 — New Heathman Hotel

712 SW Salmon St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `500993a0-a62a-417d-9e4f-fdcb2bbf5d9d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Diaper diamonds rendered as dark top-story field (pattern not modelled per-brick); roof sign omitted; S/W painted-concrete distinction noted not colour-split per edge
- Footprint plan irregular/rotated vs text rectangle; modelled footprint-rooted as-is

## Judge / review summary

Review verdicts: Verdict: **publishable**. independentReview: recorded (separate agent)
