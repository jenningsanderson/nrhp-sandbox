---
nrhp_ref: '100008329'
nrhp_refs_all:
- '100008329'
name: Carey, Judge Charles Henry and Mary Bidwell, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1950 South Carey Ln.
gers_id: 28b23d12-75d3-4029-88db-c733eba9ac20
status: held
publishable: false
held_reason: Nomination not digitized; substitute sources insufficient to verify architectural form
lon: -122.6590868
lat: 45.4490665
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008329
quality:
  verdict: held
  held_reason: Nomination not digitized; substitute sources insufficient to verify architectural form
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/100008329.py
model_file: models/oregon/multnomah/models-by-gers/28b23d12-75d3-4029-88db-c733eba9ac20.gltf
index: models/oregon/multnomah/index.yaml
---

# 100008329 — Carey, Judge Charles Henry and Mary Bidwell, House

1950 South Carey Ln., Portland, Multnomah County, Oregon.

Status **held** — held: Nomination not digitized; substitute sources insufficient to verify architectural form. GERS `28b23d12-75d3-4029-88db-c733eba9ac20`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- HELD: nomination text/photos not digitized and no reliable substitute architectural description located; roof/porch/openings unverified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100008329 Judge Charles Henry Carey House — REVIEW**

Status: **held**

Evidence: SUBSTITUTE identity only; conservative footprint massing.

Iteration (render1 -> render2, vs photos/text): Render1 retained held render2.

Gaps: Held nomination/substitute insufficient.

Script: `pipeline/manual/100008329.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.
