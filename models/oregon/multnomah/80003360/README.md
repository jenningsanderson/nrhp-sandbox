---
nrhp_ref: '80003360'
nrhp_refs_all:
- '80003360'
name: Campbell Townhouses
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1705--1719 NW Irving St. and 715--719 17th Ave.
gers_id: d585c3ee-43a9-4e1f-9bc3-900adeb6cfc1
status: finished
publishable: true
held_reason: null
lon: -122.6885655
lat: 45.5280734
eave_height_m: 9.0
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003360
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
source_script: pipeline/manual/80003360.py
model_file: models/oregon/multnomah/models-by-gers/d585c3ee-43a9-4e1f-9bc3-900adeb6cfc1.gltf
index: models/oregon/multnomah/index.yaml
---

# 80003360 — Campbell Townhouses

1705--1719 NW Irving St. and 715--719 17th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d585c3ee-43a9-4e1f-9bc3-900adeb6cfc1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003360.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unit-by-unit sunburst/tin detail simplified; L complex footprint retained
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003360 Campbell Townhouses — REVIEW**

Status: **publishable**

Evidence: Text+photos six brick units porches/bays/arches.

Iteration (render1 -> render2, vs photos/text): Render1 flat roof filled L court; segmented slabs. Render2 vs photos.

Gaps: Sunburst detail simplified.

Script: `pipeline/manual/80003360.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
