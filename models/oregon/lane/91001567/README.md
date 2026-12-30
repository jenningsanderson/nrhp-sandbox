---
nrhp_ref: '91001567'
nrhp_refs_all:
- '91001567'
name: Christian--Patterson Rental Property
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 244 E. 16th Ave.
gers_id: 23c3805c-dfb7-419f-ab1f-d53c2b847377
status: finished
publishable: true
held_reason: null
lon: -123.0890747
lat: 44.0420614
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001567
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
source_script: pipeline/manual/91001567.py
model_file: models/oregon/lane/models-by-gers/23c3805c-dfb7-419f-ab1f-d53c2b847377.gltf
index: models/oregon/lane/index.yaml
---

# 91001567 — Christian--Patterson Rental Property

244 E. 16th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `23c3805c-dfb7-419f-ab1f-d53c2b847377`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001567.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Addition volumes simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001567 Christian-Patterson Rental Property — REVIEW**

Status: **publishable**

Evidence: Text+photos Italianate hip bay brackets wings.

Iteration (render1 -> render2, vs photos/text): Render1 brackets toothy; reduced. Render2 north vs photo.

Gaps: Additions simplified.

Script: `pipeline/manual/91001567.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
