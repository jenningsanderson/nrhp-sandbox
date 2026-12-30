---
nrhp_ref: '85000364'
nrhp_refs_all:
- '85000364'
name: Citizen's Banking & Trust Co. Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 232--242 E. Main St.
gers_id: 543f5e05-2239-41de-afcd-42fdcb2f1fc0
status: finished
publishable: true
held_reason: null
lon: -122.712374
lat: 42.1956092
eave_height_m: 8.8
total_height_m: 9.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000364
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
source_script: pipeline/manual/85000364.py
model_file: models/oregon/jackson/models-by-gers/543f5e05-2239-41de-afcd-42fdcb2f1fc0.gltf
index: models/oregon/jackson/index.yaml
---

# 85000364 — Citizen's Banking & Trust Co. Building

232--242 E. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `543f5e05-2239-41de-afcd-42fdcb2f1fc0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000364.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bank vs Payne interior division not modelled
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000364 Citizen's Banking & Trust Co. Building — REVIEW**

Status: **publishable**

Evidence: Text+photos buff brick pilasters entablature parapet storefronts.

Iteration (render1 -> render2, vs photos/text): Render1 matched corner photo; retained render2.

Gaps: Interior blocks not split.

Script: `pipeline/manual/85000364.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
