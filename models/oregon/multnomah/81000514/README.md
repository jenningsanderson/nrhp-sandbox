---
nrhp_ref: '81000514'
nrhp_refs_all:
- '81000514'
name: Corkish Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2734--2740 SW 2nd Ave.
gers_id: fdc18c7a-4ac1-4a0d-9ebe-cbabe6a05dba
status: finished
publishable: true
held_reason: null
lon: -122.67957558
lat: 45.5031466
eave_height_m: 7.0
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000514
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
source_script: pipeline/manual/81000514.py
model_file: models/oregon/multnomah/models-by-gers/fdc18c7a-4ac1-4a0d-9ebe-cbabe6a05dba.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67957558
  lat: 45.5031466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000001aa54b7fab5ec02f19220269c0464083b3a5587fab5ec03830b95164c04640a362f7787cab5ec02cf8c84164c0464020c9f66b7cab5ec024e131f268c04640001aa54b7fab5ec02f19220269c04640
  bbox:
  - -122.6796476
  - 45.5030596
  - -122.6794691
  - 45.5032046
  index_anchor_offset_m: 2.09
---

# 81000514 — Corkish Apartments

2734--2740 SW 2nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fdc18c7a-4ac1-4a0d-9ebe-cbabe6a05dba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000514.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Carved/vergeboard detail simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000514 Corkish Apartments — REVIEW**

Status: **publishable**

Evidence: Text+photos Queen Anne hip cross gables slant bays shingle.

Iteration (render1 -> render2, vs photos/text): Render1 gable boxes high; lowered. Render2 west vs photo.

Gaps: Vergeboards simplified.

Script: `pipeline/manual/81000514.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
