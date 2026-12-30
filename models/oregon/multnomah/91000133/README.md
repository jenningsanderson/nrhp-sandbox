---
nrhp_ref: '91000133'
nrhp_refs_all:
- '91000133'
name: Bradley, J. S., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2111 SW. Vista Ave.
gers_id: 30b0d333-628a-4f4a-aa8f-455a81f36c2a
status: finished
publishable: true
held_reason: null
lon: -122.6980803
lat: 45.5118286
eave_height_m: 7.4
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000133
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
source_script: pipeline/manual/91000133.py
model_file: models/oregon/multnomah/models-by-gers/30b0d333-628a-4f4a-aa8f-455a81f36c2a.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000133 — Bradley, J. S., House

2111 SW. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `30b0d333-628a-4f4a-aa8f-455a81f36c2a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000133.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch curve simplified to front+south straight runs; south kitchen extension simplified into porch run
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000133 J. S. Bradley House — REVIEW**

Status: **publishable**

Evidence: Craftsman square 46ft, gables, wraparound porch, bays, brick piers/chimneys.

Iteration (render1 -> render2, vs photos/text): Render1 dormers oversized; narrowed. Render2 vs east front photo.

Gaps: Porch curve straightened.

Script: `pipeline/manual/91000133.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
