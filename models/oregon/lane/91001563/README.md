---
nrhp_ref: '91001563'
nrhp_refs_all:
- '91001563'
name: Chi Psi Fraternity House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1018 Hilyard St.
gers_id: 45a59029-20bc-4000-9851-5ea3b392544e
status: finished
publishable: true
held_reason: null
lon: -123.0825165
lat: 44.0485944
eave_height_m: 7.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001563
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
source_script: pipeline/manual/91001563.py
model_file: models/oregon/lane/models-by-gers/45a59029-20bc-4000-9851-5ea3b392544e.gltf
index: models/oregon/lane/index.yaml
---

# 91001563 — Chi Psi Fraternity House

1018 Hilyard St., Eugene, Lane County, Oregon.

Status **finished**. GERS `45a59029-20bc-4000-9851-5ea3b392544e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001563.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 1968 addition merged in footprint mass
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001563 Chi Psi Fraternity House — REVIEW**

Status: **publishable**

Evidence: Text+photos stucco English Cottage French doors gables dormers.

Iteration (render1 -> render2, vs photos/text): Render1 wing gables high; lowered. Render2 south vs photo.

Gaps: 1968 addition merged.

Script: `pipeline/manual/91001563.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
