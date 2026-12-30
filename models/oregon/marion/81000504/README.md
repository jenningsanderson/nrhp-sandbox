---
nrhp_ref: '81000504'
nrhp_refs_all:
- '81000504'
name: Boise, R. P., Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 217 State St.
gers_id: 3b335f18-2fee-47dc-b831-0456d036df15
status: finished
publishable: true
held_reason: null
lon: -123.04167482
lat: 44.9409813
eave_height_m: 9.8
total_height_m: 11.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000504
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
source_script: pipeline/manual/81000504.py
model_file: models/oregon/marion/models-by-gers/3b335f18-2fee-47dc-b831-0456d036df15.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04167482
  lat: 44.9409813
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d2e4620cacc25ec088a9e3e775784640d12346cfadc25ec0d978b0c56e784640aa7125f1a8c25ec08d710f536c78464039d62027a7c25ec0fbe0c67773784640d2e4620cacc25ec088a9e3e775784640
  bbox:
  - -123.0418585
  - 44.9408058
  - -123.0414522
  - 44.9410982
  index_anchor_offset_m: 3.56
---

# 81000504 — Boise, R. P., Building

217 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `3b335f18-2fee-47dc-b831-0456d036df15`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000504.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overhead garage door alterations (text) modelled back to storefront/dock form; signage omitted
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000504 R. P. Boise Building — REVIEW**

Status: **publishable**

Evidence: 1913 brick 84x82ft, 8-bay S/W fronts, entablature, storefront, dock.

Iteration (render1 -> render2, vs photos/text): Render1 viewed west dock; AZ to south-west. Render2 storefront/upper rhythm vs photo.

Gaps: Garage-door alterations modelled back.

Script: `pipeline/manual/81000504.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
