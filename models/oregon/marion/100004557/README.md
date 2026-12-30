---
nrhp_ref: '100004557'
nrhp_refs_all:
- '100004557'
name: Beauchamp Building
state: oregon
county: Marion
county_slug: marion
city: Stayton
address: 395 North Third Avenue
gers_id: 7317acb7-ee0e-4e98-842b-0e7237ea5af4
status: held
publishable: false
held_reason: Footprint 1862m2 merges entire block row; text building 25x100ft (232m2) modelled at text
  dims on north edge, needs rematch. Text-only (photos not digitized)
lon: -122.7925424
lat: 44.7976937
eave_height_m: 9.6
total_height_m: 10.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004557
quality:
  verdict: held
  held_reason: Footprint 1862m2 merges entire block row; text building 25x100ft (232m2) modelled at text
    dims on north edge, needs rematch. Text-only (photos not digitized)
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''footprintAreaM2'': 1862, ''textAreaM2'': 232, ''note'': ''L polygon 34.7x61.2m
    is the row; Beauchamp is its NE 30.5x7.6m strip''}'
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100004557.py
model_file: models/oregon/marion/models-by-gers/7317acb7-ee0e-4e98-842b-0e7237ea5af4.gltf
index: models/oregon/marion/index.yaml
---

# 100004557 — Beauchamp Building

395 North Third Avenue, Stayton, Marion County, Oregon.

Status **held** — held: Footprint 1862m2 merges entire block row; text building 25x100ft (232m2) modelled at text dims on north edge, needs rematch. Text-only (photos not digitized). GERS `7317acb7-ee0e-4e98-842b-0e7237ea5af4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004557.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'footprintAreaM2': 1862, 'textAreaM2': 232, 'note': 'L polygon 34.7x61.2m is the row; Beauchamp is its NE 30.5x7.6m strip'}

## Gaps

- TEXT-ONLY: nomination Photos PDF not digitized at NPS (placeholder returned); no photo review claimed
- HELD: footprint 1862m2 merges whole commercial row vs text 232m2 (25x100ft); modelled at text dims along footprint north edge to east end - needs rematch
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100004557 Beauchamp Building — REVIEW**

Status: **held**

Evidence: TEXT-ONLY (photos not digitized): 1913 concrete-block 25x100ft, storefronts N/E, dentil frieze, paired upper windows, stepped parapet.

Iteration (render1 -> render2, vs photos/text): Render1 viewed south party wall; AZ to NE corner. Render2 shows north storefront rhythm from text.

Gaps: HELD footprint merges row 1862m2 vs text 232m2; text dims modelled.

Script: `pipeline/manual/100004557.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.
