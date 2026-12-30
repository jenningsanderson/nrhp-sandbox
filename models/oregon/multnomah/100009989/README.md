---
nrhp_ref: '100009989'
nrhp_refs_all:
- '100009989'
name: Cannady, Beatrice Morrow and E.D., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2516 NE 26th Avenue
gers_id: a9ba71c3-b95c-41fe-8966-64a9e3b2bc16
status: finished
publishable: true
held_reason: null
lon: -122.63885339999999
lat: 45.54080248
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009989.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009989.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009989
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
source_script: pipeline/manual/100009989.py
model_file: models/oregon/multnomah/models-by-gers/a9ba71c3-b95c-41fe-8966-64a9e3b2bc16.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63885339999999
  lat: 45.54080248
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000085b6f704e4a85ec0f4a0455b3ac5464044f57b07e4a85ec019cb4f0537c546405de4f967e1a85ec0310d1e0137c546409fa57565e1a85ec00ce313573ac5464085b6f704e4a85ec0f4a0455b3ac54640
  bbox:
  - -122.6389178
  - 45.5407411
  - -122.6387571
  - 45.5408434
  index_anchor_offset_m: 1.69
---

# 100009989 — Cannady, Beatrice Morrow and E.D., House

2516 NE 26th Avenue, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a9ba71c3-b95c-41fe-8966-64a9e3b2bc16`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100009989.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- NPS photos not digitized; SHPO text used
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100009989 Beatrice Morrow Cannady House — REVIEW**

Status: **publishable**

Evidence: SUBSTITUTE SHPO Craftsman west porch cross gable chimney additions.

Iteration (render1 -> render2, vs photos/text): Render1 cross gable high; lowered. Render2 vs text.

Gaps: NPS photos not digitized.

Script: `pipeline/manual/100009989.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
