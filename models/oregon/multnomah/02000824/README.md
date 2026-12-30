---
nrhp_ref: 02000824
nrhp_refs_all:
- 02000824
name: Balfour--Gutherie Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 733 SW Oak St.
gers_id: 546e0c9d-64d7-42c8-a061-6d9730c2572c
status: finished
publishable: true
held_reason: null
lon: -122.67887117999999
lat: 45.52241352
eave_height_m: 9.75
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000824.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000824.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000824
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/02000824.py
model_file: models/oregon/multnomah/models-by-gers/546e0c9d-64d7-42c8-a061-6d9730c2572c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67887117999999
  lat: 45.52241352
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000dde45c2f72ab5ec031f1a20adac246409786866a6fab5ec056606d31e4c24640cb2b7c2274ab5ec05c936e4be4c24640e8e2ca3475ab5ec066a208a9dbc24640dde45c2f72ab5ec031f1a20adac24640
  bbox:
  - -122.6790287
  - 45.5222791
  - -122.6786753
  - 45.522592
  index_anchor_offset_m: 4.99
---

# 02000824 — Balfour--Gutherie Building

733 SW Oak St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `546e0c9d-64d7-42c8-a061-6d9730c2572c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000824.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Render1: flat-roof fan read as sloped dark roof - replaced with parapet band + flat deck, added window mullions. Column count distributed by bay divisions (13 total in text, corners shared); window mullion subdivision simplified
- Grade change (plinth 3ft SE to 6ft NW) shown as uniform plinth; north height 37ft noted not modelled as slope

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02000824 Balfour-Guthrie Building — REVIEW**

Status: **publishable**

Evidence: Text+Photos cache read/viewed. Trapezoidal sandstone, Oak 3/Park 6/Ankeny 4 bays, columns to entablature, spandrels, plinth, flat parapet roof, entries east-adjacent.

Iteration (render1 -> render2, vs photo): Render1 flat-roof fan read as sloped roof -> parapet band+flat deck, window mullions. Render2 vs corner photos: temple-like 2-story stone block.

Gaps/held: Grade slope uniform plinth; mullions simplified.

Script: `pipeline/manual/02000824.py` · Renders: render1, render2

### Independent review — iteration 3
Reviewer did not sculpt. Read cache Text, viewed Photos and render2, fixed largest discrepancies in `pipeline/manual/02000824.py`, reran argument `3`, viewed render3.
Status: **publishable** (held preserved: False)
Fixes: Projecting cornice band added above entablature and roof deck raised to parapet top (was open tray); stone columns widened; windows given 3-light dark mullions per bay and light spandrel insets between tiers (photos).
Remaining: Grade slope uniform plinth; parapet inner face visible in render; mullions simplified.
Renders: render1, render2, render3
