---
nrhp_ref: '99000943'
nrhp_refs_all:
- '99000943'
name: Chase Gardens Residential Grouping
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 274 S. Garden Way
gers_id: 503905da-c628-4920-bb75-4ecb1a5b0e4b
status: held
publishable: false
held_reason: Single footprint merges five-house Chase Gardens grouping; needs split into individual buildings
lon: -123.0523204
lat: 44.0589794
eave_height_m: 6.8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000943.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000943.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000943
quality:
  verdict: held
  held_reason: Single footprint merges five-house Chase Gardens grouping; needs split into individual
    buildings
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 3238 m2 ensemble footprint
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/99000943.py
model_file: models/oregon/lane/models-by-gers/503905da-c628-4920-bb75-4ecb1a5b0e4b.gltf
index: models/oregon/lane/index.yaml
---

# 99000943 — Chase Gardens Residential Grouping

274 S. Garden Way, Eugene, Lane County, Oregon.

Status **held** — held: Single footprint merges five-house Chase Gardens grouping; needs split into individual buildings. GERS `503905da-c628-4920-bb75-4ecb1a5b0e4b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000943.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

3238 m2 ensemble footprint

## Gaps

- HELD: one 3238m2 GERS footprint merges five residences/gardens; house positions schematic within footprint
- Render1->2 iteration in REVIEW.md

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000943 Chase Gardens Residential Grouping — REVIEW**

Status: **held**

Evidence: Text+photos five houses ensemble.

Iteration (render1 -> render2, vs photos/text): Render1 houses undersized in footprint; enlarged. Render2 held.

Gaps: Held single footprint merges grouping.

Script: `pipeline/manual/99000943.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.
