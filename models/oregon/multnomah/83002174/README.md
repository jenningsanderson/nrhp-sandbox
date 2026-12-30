---
nrhp_ref: '83002174'
nrhp_refs_all:
- '83002174'
name: Mizpah Presbytarian Church of East Portland
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2456 SE Tamarack Ave.
gers_id: 5d26378d-5039-411b-899a-735a32ebb5c4
status: finished
publishable: true
held_reason: null
lon: -122.64681374444444
lat: 45.50524734444444
eave_height_m: 7.1
total_height_m: 13.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002174.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002174.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002174
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/83002174.py
model_file: models/oregon/multnomah/models-by-gers/5d26378d-5039-411b-899a-735a32ebb5c4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64681374444444
  lat: 45.50524734444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000c643296b65a95ec098c4b4caa7c04640d4bbd3f860a95ec0e363c10eadc046405cad139763a95ec076b5cb6db1c046406c6b555c66a95ec0e8d84125aec04640c0df79f365a95ec06670ef75adc04640cb87fb2367a95ec066a4390dacc04640fb6a589d66a95ec02bd43f2dabc04640d18cea1967a95ec0d81d9c99aac04640c643296b65a95ec098c4b4caa7c04640
  bbox:
  - -122.6469202
  - 45.5051206
  - -122.6465437
  - 45.5054147
  index_anchor_offset_m: 6.7
---

# 83002174 — Mizpah Presbytarian Church of East Portland

2456 SE Tamarack Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `5d26378d-5039-411b-899a-735a32ebb5c4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002174.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 11.4 vs text tower 44ft=13.4m adopted for tower; nave ridge estimated
- Trefoil tracery/kingpost trusses simplified to trim gables+arched stained panels; footprint E addition slab approximated over E end

## Judge / review summary

Review verdicts: Verdict: **publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002174 Mizpah Presbyterian Church of East Portland — REVIEW**

Status: **publishable**
Evidence: Cache Text+Photos read/viewed. 1891 Carpenter Gothic, tan siding, reddish gables/trim+shingles, concrete basement, W gable+stained window, battlemented 44ft NW tower w/ porch/stairs, transepts, 1924 E addition near-flat roof.
Iteration: Render1 roofs sprawling, battlements oversized; nave/transept/addition shrunk, 4 corner battlements. Render2 vs W/N photos: tower+porch, gabled nave, flat addition.
Gaps: Tower height from text 44ft vs Overture 11.4; trefoil/kingpost detail simplified.
Script: `pipeline/manual/83002174.py` · Renders: render1/render2

### Independent review (2026-12-27, reviewer did not sculpt)
Verdict: **publishable**
Evidence: cache Text read, Photos viewed, render2/script/REVIEW/metadata inspected; render3 viewed after fix.
Largest discrepancy: Tower top only 4 corner posts; text/photos: continuous battlemented parapet with trefoil ornament on 44ft NW tower, porch/stairs below, W gable stained window, 1924 E flat-roof addition.
Fix (iteration 3): Added continuous parapet walls + merlons on all 4 tower faces to 13.85m. Render3 viewed: battlements read clearly. Tower height from text 44ft stands vs Overture 11.4.
Renders: render1/render2/render3 · Metadata iterations=3, independentReview recorded.
