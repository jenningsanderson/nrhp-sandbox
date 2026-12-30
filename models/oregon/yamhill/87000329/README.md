---
nrhp_ref: '87000329'
nrhp_refs_all:
- '87000329'
name: Avery House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 403 Church St.
gers_id: 01face28-dca6-496e-b3e4-c3179b336640
status: finished
publishable: true
held_reason: null
lon: -123.0790612
lat: 45.22147176
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000329
  review: pipeline/manual-review/87000329-REVIEW.md
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87000329.py
model_file: models/oregon/yamhill/models-by-gers/01face28-dca6-496e-b3e4-c3179b336640.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.0790612
  lat: 45.22147176
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000005000000e03ce64d0fc55ec0d96cf651579c4640e1421ec10dc55ec0859675ff589c46400ad39c610fc55ec054d856fd5b9c4640bcea01f310c55ec07e2f2a4e5a9c4640e03ce64d0fc55ec0d96cf651579c4640
  bbox:
  - -123.0791595
  - 45.2214148
  - -123.0789645
  - 45.2215573
  index_anchor_offset_m: 1.58
---

# 87000329 — Avery House

403 Church St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `01face28-dca6-496e-b3e4-c3179b336640`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Survey text brief
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)
