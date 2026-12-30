---
nrhp_ref: '89001857'
nrhp_refs_all:
- '89001857'
name: Clark, Robert F. and Elizabeth, House
state: oregon
county: Baker
county_slug: baker
city: Baker
address: 1522 Washington Ave.
gers_id: ff748c48-d64f-4a5f-bfeb-3de51680ccbe
status: finished
publishable: true
held_reason: null
lon: -117.8239556
lat: 44.7773555
eave_height_m: 8.0
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001857.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001857.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001857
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
source_script: pipeline/manual/89001857.py
model_file: models/oregon/baker/models-by-gers/ff748c48-d64f-4a5f-bfeb-3de51680ccbe.gltf
index: models/oregon/baker/index.yaml
---

# 89001857 — Clark, Robert F. and Elizabeth, House

1522 Washington Ave., Baker, Baker County, Oregon.

Status **finished**. GERS `ff748c48-d64f-4a5f-bfeb-3de51680ccbe`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001857.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage/pumphouse excluded
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001857 Robert F. Clark House — REVIEW**

Status: **publishable**

Evidence: Text+photos Italianate bay portico brackets quoins.

Iteration (render1 -> render2, vs photos/text): Render1 brackets toothy; reduced. Render2 south vs photo.

Gaps: Garage excluded.

Script: `pipeline/manual/89001857.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
