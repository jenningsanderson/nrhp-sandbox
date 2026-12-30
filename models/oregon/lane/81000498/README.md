---
nrhp_ref: '81000498'
nrhp_refs_all:
- '81000498'
name: Calkins, Windsor W., House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 588 E. 11th Ave.
gers_id: 42314f41-3fdc-4d1d-a767-773360f23c21
status: finished
publishable: true
held_reason: null
lon: -123.0839545
lat: 44.0474388
eave_height_m: 7.4
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000498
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
source_script: pipeline/manual/81000498.py
model_file: models/oregon/lane/models-by-gers/42314f41-3fdc-4d1d-a767-773360f23c21.gltf
index: models/oregon/lane/index.yaml
---

# 81000498 — Calkins, Windsor W., House

588 E. 11th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `42314f41-3fdc-4d1d-a767-773360f23c21`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000498.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Kitchen wing merged in footprint mass; tower facets simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000498 Windsor W. Calkins House — REVIEW**

Status: **publishable**

Evidence: Text+photos Queen Anne tower, veranda N/E, cross gables, bays.

Iteration (render1 -> render2, vs photos/text): Render1 cross boxes blank; lowered. Render2 tower/veranda vs photo.

Gaps: Kitchen wing merged.

Script: `pipeline/manual/81000498.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
