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
lon: -123.1143657
lat: 44.048635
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
