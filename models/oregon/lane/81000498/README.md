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
lon: -123.08395544545455
lat: 44.047443245454545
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
anchor:
  lon: -123.08395544545455
  lat: 44.047443245454545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000c4fd91335ec55ec01fa1664815064640ab84dd6660c55ec07ed7b15b150646404660ac6f60c55ec0f69dba4d130646409fd623c360c55ec0b5dc3e5013064640da92b0ca60c55ec0b686527b11064640f3052d2460c55ec039094a761106464004430c2a60c55ec0393d940d10064640cabac9b95ec55ec016c3d5011006464023be13b35ec55ec0c7f143a5110646403b76ab425ec55ec074f3e8a111064640c4fd91335ec55ec01fa1664815064640
  bbox:
  - -123.0840327
  - 44.0473635
  - -123.0838746
  - 44.0475268
  index_anchor_offset_m: 0.5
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
