---
nrhp_ref: '100003451'
nrhp_refs_all:
- '100003451'
name: Blakely, Charles O. and Carie C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2203 SE Pine St.
gers_id: 3398de09-2f29-45e5-a851-60b2d68993de
status: finished
publishable: true
held_reason: null
lon: -122.6432772
lat: 45.5208785
eave_height_m: 6.4
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003451.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003451.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003451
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
source_script: pipeline/manual/100003451.py
model_file: models/oregon/multnomah/models-by-gers/3398de09-2f29-45e5-a851-60b2d68993de.gltf
index: models/oregon/multnomah/index.yaml
---

# 100003451 — Blakely, Charles O. and Carie C., House

2203 SE Pine St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3398de09-2f29-45e5-a851-60b2d68993de`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003451.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- TEXT-ONLY: Photos PDF not digitized at NPS; no photo review claimed. SW angled facade approximated at chamfered footprint corner
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100003451 Blakely House — REVIEW**

Status: **publishable**

Evidence: TEXT-ONLY: Queen Anne/Stick butterfly L, 3 gables, fish-scale gables, SW porch/balcony, bays.

Iteration (render1 -> render2, vs photos/text): Render1 SW gable spiked, porch slabs floated; lowered gable, added posts/rail. Render2 massing vs text.

Gaps: Photos not digitized; SW angle approximated.

Script: `pipeline/manual/100003451.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
