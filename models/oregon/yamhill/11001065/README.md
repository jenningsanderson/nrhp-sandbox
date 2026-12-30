---
nrhp_ref: '11001065'
nrhp_refs_all:
- '11001065'
name: Buchanan Cellers Mill
state: oregon
county: Yamhill
county_slug: yamhill
city: McMinnville
address: 855 NE. 5th St.
gers_id: 557f7f09-2c24-4293-be90-988466ef8163
status: finished
publishable: true
held_reason: null
lon: -123.18957399473685
lat: 45.21172844210526
eave_height_m: 15.8
total_height_m: 20.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11001065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11001065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11001065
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
source_script: pipeline/manual/11001065.py
model_file: models/oregon/yamhill/models-by-gers/557f7f09-2c24-4293-be90-988466ef8163.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.18957399473685
  lat: 45.21172844210526
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000692cabfa26cc5ec01700998c199b4640f76d2d3828cc5ec0c3013e89199b4640e5304e3228cc5ec061b0d128139b46400e9eae931fcc5ec097676f3a139b4640ccdc32961fcc5ec090e67e3d159b46407afeb4511dcc5ec037e33444159b46404a7a185a1dcc5ec0d49409641b9b46404533aa671ccc5ec0f736a2201d9b4640a90c88b51dcc5ec08bc22e8a1e9b4640a996be211ecc5ec05595c7e41e9b464043554ca51fcc5ec0fef9111a1c9b4640e301c00c21cc5ec0c73c3c951d9b4640b3637ec921cc5ec027d5e3631c9b4640e4326e6a20cc5ec0dae1afc91a9b4640901d0a5520cc5ec0cf392e99199b4640f9d5c16625cc5ec07c0dc171199b4640ff08c38025cc5ec01c47077f1a9b46401645590927cc5ec0feff498d1a9b4640692cabfa26cc5ec01700998c199b4640
  bbox:
  - -123.1899548
  - 45.2115222
  - -123.1892337
  - 45.2118803
  index_anchor_offset_m: 9.43
---

# 11001065 — Buchanan Cellers Mill

855 NE. 5th St., McMinnville, Yamhill County, Oregon.

Status **finished**. GERS `557f7f09-2c24-4293-be90-988466ef8163`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11001065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- TEXT-ONLY: Photos PDF not digitized at NPS; bin lobe angled footprint approximated as rotated block, sign as blank band
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11001065 Buchanan Cellers Mill — REVIEW**

Status: **publishable**

Evidence: TEXT-ONLY: 5.5st mill + east warehouse + north bins, grey siding/metal.

Iteration (render1 -> render2, vs photos/text): Render1 viewed bins rear; AZ south. Render2 mill/warehouse south vs text.

Gaps: Photos not digitized; sign blank band.

Script: `pipeline/manual/11001065.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
