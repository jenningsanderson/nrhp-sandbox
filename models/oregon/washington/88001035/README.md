---
nrhp_ref: '88001035'
nrhp_refs_all:
- '88001035'
name: Blank, Stephen and Parthena M., House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 2117 A St.
gers_id: 5757ed6b-6b0d-4941-b5db-3b7a455e3e56
status: finished
publishable: true
held_reason: null
lon: -123.11355017777777
lat: 45.52149826666667
eave_height_m: 6.1
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001035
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
source_script: pipeline/manual/88001035.py
model_file: models/oregon/washington/models-by-gers/5757ed6b-6b0d-4941-b5db-3b7a455e3e56.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -123.11355017777777
  lat: 45.52149826666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007e5182fe42c75ec06f9978acbec24640131159ff42c75ec0d3ce7a42c0c24640b966971444c75ec03e0fa441c0c2464084c6021544c75ec0c149e4ccc0c246406c5386bb44c75ec02c8a0dccc0c24640cb72c8bc44c75ec01f3240fdc2c24640dcee8a8546c75ec08a7269fcc2c24640b26fdd8346c75ec01b9b1da9bec246407e5182fe42c75ec06f9978acbec24640
  bbox:
  - -123.1136793
  - 45.5214435
  - -123.113464
  - 45.5215756
  index_anchor_offset_m: 7.57
---

# 88001035 — Blank, Stephen and Parthena M., House

2117 A St., Forest Grove, Washington County, Oregon.

Status **finished**. GERS `5757ed6b-6b0d-4941-b5db-3b7a455e3e56`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001035.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- East additions modelled as one 1.5-story volume (text: two additions); porch southern third lost per text, modelled present length
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88001035 Blank House — REVIEW**

Status: **publishable**

Evidence: Greek Revival gable-front-and-wing, white weatherboard, west porch/bays, low roofs.

Iteration (render1 -> render2, vs photos/text): Render1 east addition roof high; lowered. Render2 west front vs photo.

Gaps: East additions as one volume.

Script: `pipeline/manual/88001035.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
