---
nrhp_ref: '90001509'
nrhp_refs_all:
- '90001509'
name: Cumberland Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1405 SW Park Ave.
gers_id: 1d6f2e3e-3b58-472e-8246-99d0998b226f
status: finished
publishable: true
held_reason: null
lon: -122.68404759090909
lat: 45.51501044545454
eave_height_m: 15.2
total_height_m: 16.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001509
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
source_script: pipeline/manual/90001509.py
model_file: models/oregon/multnomah/models-by-gers/1d6f2e3e-3b58-472e-8246-99d0998b226f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68404759090909
  lat: 45.51501044545454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000007edbb86ac3ab5ec09f7d40fbecc146407b95c679c9ab5ec0b5e1b034f0c146404b0e8e48caab5ec0101f7d38edc146401c17c4f6c9ab5ec0d434de0cedc14640f8263c57caab5ec0bd265aa8ebc146406913cc3dc9ab5ec040f10813ebc1464046820420c9ab5ec06afaec80ebc14640b9bc83e9c5ab5ec0ee540acbe9c14640b3ce9d05c6ab5ec0d6880563e9c1464001e54a98c4ab5ec089a93ea1e8c146407edbb86ac3ab5ec09f7d40fbecc14640
  bbox:
  - -122.6842249
  - 45.5149118
  - -122.6838023
  - 45.515143
  index_anchor_offset_m: 3.07
---

# 90001509 — Cumberland Apartments

1405 SW Park Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1d6f2e3e-3b58-472e-8246-99d0998b226f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001509.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Letter C omitted; fire escape simplified out
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001509 Cumberland Apartments — REVIEW**

Status: **publishable**

Evidence: Text+photos Jacobethan oriels Tudor entry stepped parapet.

Iteration (render1 -> render2, vs photos/text): Render1 roof slab inset; enlarged. Render2 east/north vs photo.

Gaps: Letter C omitted.

Script: `pipeline/manual/90001509.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
