---
nrhp_ref: '100005321'
nrhp_refs_all:
- '100005321'
name: Buena Vista Social Clubhouse
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 1601 Jackson St.
gers_id: 9a40e3bb-7dc9-4e1c-9f9a-3bd6cdf7ad91
status: finished
publishable: true
held_reason: null
lon: -122.59324609999999
lat: 45.36057038
eave_height_m: 4.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005321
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
source_script: pipeline/manual/100005321.py
model_file: models/oregon/clackamas/models-by-gers/9a40e3bb-7dc9-4e1c-9f9a-3bd6cdf7ad91.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.59324609999999
  lat: 45.36057038
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ec681ceaf7a55ec02e5f4d5425ae464088050830f6a55ec0b003e78c28ae4640581f0f7df7a55ec008d3e6ee29ae4640bc822337f9a55ec0f26e76b526ae4640ec681ceaf7a55ec02e5f4d5425ae4640
  bbox:
  - -122.5933359
  - 45.3605142
  - -122.5931511
  - 45.3606547
  index_anchor_offset_m: 1.56
---

# 100005321 — Buena Vista Social Clubhouse

1601 Jackson St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `9a40e3bb-7dc9-4e1c-9f9a-3bd6cdf7ad91`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005321.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch/opening layout inferred from folk clubhouse form, not verified in nomination photos; label retained
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005321 Buena Vista Social Clubhouse — REVIEW**

Status: **publishable**

Evidence: SUBSTITUTE National Folk weatherboard/asphalt, footprint-rooted.

Iteration (render1 -> render2, vs photos/text): Render1 gable twisted; rebuilt rectangular gable. Render2 vs substitute.

Gaps: Nomination not digitized; porch/openings inferred labelled.

Script: `pipeline/manual/100005321.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
