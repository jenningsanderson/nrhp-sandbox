---
nrhp_ref: '79002043'
nrhp_refs_all:
- '79002043'
name: Cross, Harvey, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 809 Washington St.
gers_id: 9581caa0-c79d-44c5-9fa6-47e683982335
status: finished
publishable: true
held_reason: null
lon: -122.6042831
lat: 45.35748382857143
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002043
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
source_script: pipeline/manual/79002043.py
model_file: models/oregon/clackamas/models-by-gers/9581caa0-c79d-44c5-9fa6-47e683982335.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.6042831
  lat: 45.35748382857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000007929d082aba65ec068d608b3bfad4640674e4d38aaa65ec0c6489b4fc2ad4640d770ec34ada65ec060d3de3bc5ad464053477d48aea65ec001eb820bc3ad4640c5a63a89ada65ec0f0c74851c2ad4640240b98c0ada65ec0af7c96e7c1ad46407929d082aba65ec068d608b3bfad4640
  bbox:
  - -122.6043874
  - 45.3574127
  - -122.6041394
  - 45.3575816
  index_anchor_offset_m: 2.68
---

# 79002043 — Cross, Harvey, House

809 Washington St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `9581caa0-c79d-44c5-9fa6-47e683982335`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002043.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Veranda balusters as rails
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002043 Harvey Cross House — REVIEW**

Status: **publishable**

Evidence: Text+photos Italianate L double veranda bay segmental.

Iteration (render1 -> render2, vs photos/text): Render1 retained render2 vs east photo.

Gaps: Balusters as rails.

Script: `pipeline/manual/79002043.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
