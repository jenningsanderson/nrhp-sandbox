---
nrhp_ref: '04001264'
nrhp_refs_all:
- '04001264'
name: Bruening, Henry C. and Wilhemina, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5919 N. Williams
gers_id: f4b6eb0f-4929-4ff9-a849-a64f0a119c4c
status: finished
publishable: true
held_reason: null
lon: -122.66722750000001
lat: 45.565983779999996
eave_height_m: 7.1
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001264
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
source_script: pipeline/manual/04001264.py
model_file: models/oregon/multnomah/models-by-gers/f4b6eb0f-4929-4ff9-a849-a64f0a119c4c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66722750000001
  lat: 45.565983779999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f1c7a30ab5aa5ec0de5dc2fc70c84640bd619115b2aa5ec061e0b9f770c84640c9827813b2aa5ec077e805e973c84640fde88a08b5aa5ec0f4650eee73c84640f1c7a30ab5aa5ec0de5dc2fc70c84640
  bbox:
  - -122.6672999
  - 45.5659475
  - -122.6671189
  - 45.5660379
  index_anchor_offset_m: 1.72
---

# 04001264 — Bruening, Henry C. and Wilhemina, House

5919 N. Williams, Portland, Multnomah County, Oregon.

Status **finished**. GERS `f4b6eb0f-4929-4ff9-a849-a64f0a119c4c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001264.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage SW lot excluded (separate, not in footprint); balusters as rail bands
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04001264 Bruening House — REVIEW**

Status: **publishable**

Evidence: Craftsman foursquare hip dormers, east porch, chimneys, sleeping porch.

Iteration (render1 -> render2, vs photos/text): Render1 chimneys oversized; slimmed/lowered. Render2 vs east photo.

Gaps: Garage excluded.

Script: `pipeline/manual/04001264.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
