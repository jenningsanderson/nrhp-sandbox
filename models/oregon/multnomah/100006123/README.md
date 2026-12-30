---
nrhp_ref: '100006123'
nrhp_refs_all:
- '100006123'
name: Cook, Jacob H. and Etna M., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5631 SE Belmont St.
gers_id: f34a2de9-6d1b-4096-91d2-ccc9c2de86b2
status: finished
publishable: true
held_reason: null
lon: -122.6053039
lat: 45.5170126
eave_height_m: 9.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006123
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
source_script: pipeline/manual/100006123.py
model_file: models/oregon/multnomah/models-by-gers/f34a2de9-6d1b-4096-91d2-ccc9c2de86b2.gltf
index: models/oregon/multnomah/index.yaml
---

# 100006123 — Cook, Jacob H. and Etna M., House

5631 SE Belmont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f34a2de9-6d1b-4096-91d2-ccc9c2de86b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006123.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination not digitized; roof/side detail inferred from massing
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100006123 Jacob H. Cook House — REVIEW**

Status: **publishable**

Evidence: SUBSTITUTE Neoclassical Tuscan portico porch balconies.

Iteration (render1 -> render2, vs photos/text): Render1 cross volume high; lowered. Render2 vs substitute.

Gaps: Nomination not digitized.

Script: `pipeline/manual/100006123.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
