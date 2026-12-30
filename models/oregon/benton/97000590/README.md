---
nrhp_ref: '97000590'
nrhp_refs_all:
- '97000590'
name: Bethers, George W., House
state: oregon
county: Benton
county_slug: benton
city: Philomath
address: 225 N. 8th St.
gers_id: d1a47d9d-30e2-47d4-b273-8092c265a23f
status: finished
publishable: true
held_reason: null
lon: -123.3749506
lat: 44.5416255
eave_height_m: 5.9
total_height_m: 10.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000590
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
source_script: pipeline/manual/97000590.py
model_file: models/oregon/benton/models-by-gers/d1a47d9d-30e2-47d4-b273-8092c265a23f.gltf
index: models/oregon/benton/index.yaml
---

# 97000590 — Bethers, George W., House

225 N. 8th St., Philomath, Benton County, Oregon.

Status **finished**. GERS `d1a47d9d-30e2-47d4-b273-8092c265a23f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000590.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Porch modelled in described 1900 historic form though absent in 1996 restoration photos - labelled inference; north wing roof form from footprint+photos
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000590 George W. Bethers House — REVIEW**

Status: **publishable**

Evidence: Gothic vernacular cross-gable, diamond gable window, picture window, porch S/E in 1900 form.

Iteration (render1 -> render2, vs photos/text): Render1 viewed rear; AZ south. Render2 front gable/diamond/porch match text+photo form.

Gaps: Porch absent in 1996 photos, modelled as described historic form.

Script: `pipeline/manual/97000590.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
