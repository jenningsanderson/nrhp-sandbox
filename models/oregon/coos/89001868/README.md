---
nrhp_ref: '89001868'
nrhp_refs_all:
- '89001868'
name: Coos Bay National Bank Building
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 201 Central Ave.
gers_id: 63902120-3620-4eae-8f6a-93b3a37f1828
status: finished
publishable: true
held_reason: null
lon: -124.2144272
lat: 43.3677672
eave_height_m: 9.6
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001868.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001868.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001868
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
source_script: pipeline/manual/89001868.py
model_file: models/oregon/coos/models-by-gers/63902120-3620-4eae-8f6a-93b3a37f1828.gltf
index: models/oregon/coos/index.yaml
---

# 89001868 — Coos Bay National Bank Building

201 Central Ave., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `63902120-3620-4eae-8f6a-93b3a37f1828`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001868.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Lost low dome not restored; acroteria simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001868 Coos Bay National Bank Building — REVIEW**

Status: **publishable**

Evidence: Text+photos rotunda Ionic entablature arched entry bays.

Iteration (render1 -> render2, vs photos/text): Render1 rotunda cap open; added attic cap. Render2 NE vs photo.

Gaps: Dome lost not restored.

Script: `pipeline/manual/89001868.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
