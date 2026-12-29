---
nrhp_ref: '16000604'
nrhp_refs_all:
- '16000604'
name: Vancouver Avenue First Baptist Church
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3138 N. Vancouver Ave.
gers_id: 3632e11d-f2b4-4a44-b8d6-07f1271cfe67
status: held
publishable: false
held_reason: 'merged footprint: church + parsonage + 1973 annex in one Overture polygon'
lon: -122.6676193
lat: 45.5458564
eave_height_m: 7.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000604
  review: pipeline/manual-review/16000604-REVIEW.md
quality:
  verdict: held
  held_reason: 'merged footprint: church + parsonage + 1973 annex in one Overture polygon'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint bbox 37x29m/741m2 vs church documented 26x18m; east block is annex/parsonage
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **HELD — merged footprint (church + moved parsonage + 1973
    SE annex) | Verdict: **HELD preserved — merged footprint (church + 1958 addition + 1973 office; parsonage
    not in polygon) independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/16000604.py
model_file: models/oregon/multnomah/models-by-gers/3632e11d-f2b4-4a44-b8d6-07f1271cfe67.gltf
index: models/oregon/multnomah/index.yaml
---

# 16000604 — Vancouver Avenue First Baptist Church

3138 N. Vancouver Ave., Portland, Multnomah County, Oregon.

Status **held** — held: merged footprint: church + parsonage + 1973 annex in one Overture polygon. GERS `3632e11d-f2b4-4a44-b8d6-07f1271cfe67`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000604.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint bbox 37x29m/741m2 vs church documented 26x18m; east block is annex/parsonage

## Gaps

- HELD: footprint merges church + 1958 east addition + 1973 SE office in one polygon; parsonage (SW) is not in this polygon and is not massed
- South elevation partly obscured in sources; spire/parapet heights estimated from appendix photos

## Judge / review summary

Review verdicts: Verdict: **HELD — merged footprint (church + moved parsonage + 1973 SE annex) | Verdict: **HELD preserved — merged footprint (church + 1958 addition + 1973 office; parsonage not in polygon) independentReview: recorded (separate agent)
