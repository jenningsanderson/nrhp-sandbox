---
nrhp_ref: '87001537'
nrhp_refs_all:
- '87001537'
name: Chambers, Frank L. and Ida H., House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1006 Taylor St.
gers_id: e852bdf1-eca1-40c3-bf4f-f071565afc99
status: finished
publishable: true
held_reason: null
lon: -123.114351685
lat: 44.04864612
eave_height_m: 5.9
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001537.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001537.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001537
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
source_script: pipeline/manual/87001537.py
model_file: models/oregon/lane/models-by-gers/e852bdf1-eca1-40c3-bf4f-f071565afc99.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.114351685
  lat: 44.04864612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000140000006568e15751c75ec0e8d8e66b3b0646406568e15751c75ec0be1182fa3b0646403b87d79a52c75ec0be1182fa3b0646403b87d79a52c75ec070ea03c93b06464017974ffb52c75ec070ea03c93b0646404d37e4fa52c75ec0fa1bfee439064640d0e7ed1953c75ec0655c27e4390646400588821953c75ec00dd5def13706464035e1a82652c75ec0a294b5f23706464035e1a82652c75ec02bc0779b37064640123c743051c75ec0c07f4e9c37064640123c743051c75ec013dacde737064640548d5e0d50c75ec03d597be937064640e94c350e50c75ec0e954e872390646408fbc186f50c75ec054951172390646405a1c846f50c75ec07db262b83a064640e375583c50c75ec05f99b7ea3a06464036e7e09950c75ec06ab702af3b064640b9c5fcdc50c75ec0e8d8e66b3b0646406568e15751c75ec0e8d8e66b3b064640
  bbox:
  - -123.1144471
  - 44.048572
  - -123.114261
  - 44.0487054
  index_anchor_offset_m: 1.66
---

# 87001537 — Chambers, Frank L. and Ida H., House

1006 Taylor St., Eugene, Lane County, Oregon.

Status **finished**. GERS `e852bdf1-eca1-40c3-bf4f-f071565afc99`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001537.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Cresting/eaves ornament simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001537 Frank L. Chambers House — REVIEW**

Status: **publishable**

Evidence: Text+photos Victorian cottage turret porch off-white/green.

Iteration (render1 -> render2, vs photos/text): Render1 cross volume high; lowered. Render2 vs photo.

Gaps: Cresting simplified.

Script: `pipeline/manual/87001537.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
