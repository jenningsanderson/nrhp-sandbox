---
nrhp_ref: '99000643'
nrhp_refs_all:
- '99000643'
name: Bramhall, Jennie, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5125 NE Garfield Ave.
gers_id: 602ea638-1afb-4646-9dd7-79a98742e2b7
status: finished
publishable: true
held_reason: null
lon: -122.66298379999999
lat: 45.56028718571429
eave_height_m: 7.6
total_height_m: 14.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000643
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
source_script: pipeline/manual/99000643.py
model_file: models/oregon/multnomah/models-by-gers/602ea638-1afb-4646-9dd7-79a98742e2b7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66298379999999
  lat: 45.56028718571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000007a4501ec6daa5ec01fe10f9ab8c74640f0cb4f6070aa5ec072df6a9db8c74640e4aa686270aa5ec002d4d4b2b5c7464063aaaae16caa5ec08556ccadb5c74640392bfddf6caa5ec01f9f909db7c746400f05d8ec6daa5ec0491e3e9fb7c746407a4501ec6daa5ec01fe10f9ab8c74640
  bbox:
  - -122.6631094
  - 45.5602319
  - -122.6628952
  - 45.5603215
  index_anchor_offset_m: 3.16
---

# 99000643 — Bramhall, Jennie, House

5125 NE Garfield Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `602ea638-1afb-4646-9dd7-79a98742e2b7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000643.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Portico curve simplified to straight east run + wrap decks; wreath course as trim band
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000643 Bramhall House — REVIEW**

Status: **publishable**

Evidence: Concrete-block Queen Anne, turret conical, portico, bays, crossed gable.

Iteration (render1 -> render2, vs photos/text): Render1 cross-gable triangles wrong material; corrected. Render2 turret/portico vs east photo.

Gaps: Portico curve straightened.

Script: `pipeline/manual/99000643.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
