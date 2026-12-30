---
nrhp_ref: '93000919'
nrhp_refs_all:
- '93000919'
name: Crosley, Harry A., House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 2125 A St.
gers_id: 7e3114f3-3fea-4765-98f4-f21a8aa704f2
status: finished
publishable: true
held_reason: null
lon: -123.1135609
lat: 45.5217172
eave_height_m: 6.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000919.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000919.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000919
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
source_script: pipeline/manual/93000919.py
model_file: models/oregon/washington/models-by-gers/7e3114f3-3fea-4765-98f4-f21a8aa704f2.gltf
index: models/oregon/washington/index.yaml
---

# 93000919 — Crosley, Harry A., House

2125 A St., Forest Grove, Washington County, Oregon.

Status **finished**. GERS `7e3114f3-3fea-4765-98f4-f21a8aa704f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000919.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Eastlake ornament simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000919 Harry A. Crosley House — REVIEW**

Status: **publishable**

Evidence: Text+photos Queen Anne cross/hip bays porch.

Iteration (render1 -> render2, vs photos/text): Render1 roof boxes blank; lowered. Render2 west vs photo.

Gaps: Eastlake simplified.

Script: `pipeline/manual/93000919.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
