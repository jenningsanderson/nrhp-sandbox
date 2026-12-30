---
nrhp_ref: 09000061
nrhp_refs_all:
- 09000061
name: Boyer, Clarence and Ethel, House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1138 E. 22nd Ave.
gers_id: d85bee54-35f9-49fa-9491-725472f83e5e
status: finished
publishable: true
held_reason: null
lon: -123.0756513
lat: 44.0353715
eave_height_m: 7.0
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000061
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
source_script: pipeline/manual/09000061.py
model_file: models/oregon/lane/models-by-gers/d85bee54-35f9-49fa-9491-725472f83e5e.gltf
index: models/oregon/lane/index.yaml
---

# 09000061 — Boyer, Clarence and Ethel, House

1138 E. 22nd Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `d85bee54-35f9-49fa-9491-725472f83e5e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/09000061.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- TEXT-ONLY: Photos PDF not digitized at NPS; later garage excluded (not in footprint, non-original per text)
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**09000061 Boyer House — REVIEW**

Status: **publishable**

Evidence: TEXT-ONLY: Georgian Revival brick, steep hip, portico, dormers, shutters.

Iteration (render1 -> render2, vs photos/text): Render1 north facade matched text symmetry; retained render2.

Gaps: Photos not digitized; garage excluded.

Script: `pipeline/manual/09000061.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
