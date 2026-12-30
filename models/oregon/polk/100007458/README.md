---
nrhp_ref: '100007458'
nrhp_refs_all:
- '100007458'
name: Burford-Stanley House
state: oregon
county: Polk
county_slug: polk
city: Monmouth
address: 342 Monmouth Ave. South
gers_id: 9819fe9f-b486-4307-b131-56787a9aab6a
status: finished
publishable: true
held_reason: null
lon: -123.23783952857143
lat: 44.8459047
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007458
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
source_script: pipeline/manual/100007458.py
model_file: models/oregon/polk/models-by-gers/9819fe9f-b486-4307-b131-56787a9aab6a.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.23783952857143
  lat: 44.8459047
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000004d5f741e3acf5ec05ab7e633456c46402b082f0b37cf5ec0a7b05241456c464008a5791137cf5ec082ceff06486c46401997056e38cf5ec070912001486c4640ef17586c38cf5ec01dad6a49476c4640007d11233acf5ec0e1f0dd41476c46404d5f741e3acf5ec05ab7e633456c4640
  bbox:
  - -123.2379234
  - 44.8458619
  - -123.2377346
  - 44.8459481
  index_anchor_offset_m: 1.45
---

# 100007458 — Burford-Stanley House

342 Monmouth Ave. South, Monmouth, Polk County, Oregon.

Status **finished**. GERS `9819fe9f-b486-4307-b131-56787a9aab6a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007458.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination photos not digitized at NPS; SHPO text used, porch posts simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007458 Burford-Stanley House — REVIEW**

Status: **publishable**

Evidence: SUBSTITUTE SHPO nomination 1857 side-gable, hip porch, kitchen wing.

Iteration (render1 -> render2, vs photos/text): Render1 matched text massing; retained render2.

Gaps: NPS photos not digitized.

Script: `pipeline/manual/100007458.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
