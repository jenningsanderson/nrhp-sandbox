---
nrhp_ref: '83002168'
nrhp_refs_all:
- '83002168'
name: Bergman, Joseph, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2134 NW Hoyt St.
gers_id: fa0d8d34-c8e5-477a-9e0f-0195315c7978
status: finished
publishable: true
held_reason: null
lon: -122.69524991538462
lat: 45.526842800000004
eave_height_m: 8.9
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002168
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
source_script: pipeline/manual/83002168.py
model_file: models/oregon/multnomah/models-by-gers/fa0d8d34-c8e5-477a-9e0f-0195315c7978.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69524991538462
  lat: 45.526842800000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000e30396b77eac5ec020ddbefd6fc346407176c6527fac5ec00ea0dff76fc34640e81cf2857fac5ec0266ce45f70c34640eeab17e87fac5ec091ac0d5f70c346407778190f80ac5ec0e42032f66fc346402adbd14980ac5ec0e42032f66fc3464077bd344580ac5ec034cae9a16cc3464060110d9c7dac5ec0dac69fa86cc3464049cf3ea07dac5ec0cdde63fa6fc34640076ae7ea7dac5ec0381f8df96fc34640b4b0a71d7eac5ec0bb2bbb6070c3464060538c987eac5ec0d26d895c70c34640e30396b77eac5ec020ddbefd6fc34640
  bbox:
  - -122.6953301
  - 45.5267527
  - -122.6951666
  - 45.526867
  index_anchor_offset_m: 4.3
---

# 83002168 — Bergman, Joseph, House

2134 NW Hoyt St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fa0d8d34-c8e5-477a-9e0f-0195315c7978`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002168.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bay polygonal sides simplified (front 3-window faces modelled, angled facets as box sides); bracket pairs as cornice blocks front/back
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002168 Joseph Bergman House — REVIEW**

Status: **publishable**

Evidence: 1885 Italianate villa, twin polygonal bays, arcaded porch, low hip bracketed cornice.

Iteration (render1 -> render2, vs photos/text): Render1 front matched photo; retained render2.

Gaps: Bay facets simplified.

Script: `pipeline/manual/83002168.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
