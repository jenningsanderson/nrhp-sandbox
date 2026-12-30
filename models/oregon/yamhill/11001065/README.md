---
nrhp_ref: '11001065'
nrhp_refs_all:
- '11001065'
name: Buchanan Cellers Mill
state: oregon
county: Yamhill
county_slug: yamhill
city: McMinnville
address: 855 NE. 5th St.
gers_id: 557f7f09-2c24-4293-be90-988466ef8163
status: finished
publishable: true
held_reason: null
lon: -123.1896223
lat: 45.2116503
eave_height_m: 15.8
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11001065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11001065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11001065
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/11001065.py
model_file: models/oregon/yamhill/models-by-gers/557f7f09-2c24-4293-be90-988466ef8163.gltf
index: models/oregon/yamhill/index.yaml
---

# 11001065 — Buchanan Cellers Mill

855 NE. 5th St., McMinnville, Yamhill County, Oregon.

Status **finished**. GERS `557f7f09-2c24-4293-be90-988466ef8163`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11001065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- TEXT-ONLY: Photos PDF not digitized at NPS; bin lobe angled footprint approximated as rotated block, sign as blank band
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11001065 Buchanan Cellers Mill — REVIEW**

Status: **publishable**

Evidence: TEXT-ONLY: 5.5st mill + east warehouse + north bins, grey siding/metal.

Iteration (render1 -> render2, vs photos/text): Render1 viewed bins rear; AZ south. Render2 mill/warehouse south vs text.

Gaps: Photos not digitized; sign blank band.

Script: `pipeline/manual/11001065.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
