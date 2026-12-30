---
nrhp_ref: '80003360'
nrhp_refs_all:
- '80003360'
name: Campbell Townhouses
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1705--1719 NW Irving St. and 715--719 17th Ave.
gers_id: d585c3ee-43a9-4e1f-9bc3-900adeb6cfc1
status: finished
publishable: true
held_reason: null
lon: -122.68871988387096
lat: 45.52809166774194
eave_height_m: 9.0
total_height_m: 9.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003360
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
source_script: pipeline/manual/80003360.py
model_file: models/oregon/multnomah/models-by-gers/d585c3ee-43a9-4e1f-9bc3-900adeb6cfc1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68871988387096
  lat: 45.52809166774194
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001f00000092b06f2711ac5ec0e02bbaf59ac34640a4ed4e2d11ac5ec0e6a03a0c9cc346400da9a27815ac5ec03f7672e19bc3464066acec7115ac5ec0db9c94939ac34640084ec7ad13ac5ec0105432a59ac34640146faeab13ac5ec06acd45329ac3464049f59d5f14ac5ec0c3d08f2b9ac34640a2f8e75814ac5ec0c404dac298c34640856fab6a13ac5ec0294014cc98c346405bf0fd6813ac5ec0c4a8b57a98c346409d58f15712ac5ec0bea3c68498c346408b1b125212ac5ec02a745e6397c34640a26eb1ec13ac5ec01e3c6e5397c34640e42f2dea13ac5ec0c580dbc996c346403dbdad4f14ac5ec0ddc2a9c596c34640d8987c5814ac5ec088ec287398c3464043ed123015ac5ec0b870c56a98c34640fb0f9f2a15ac5ec0d675036097c34640d1031f8315ac5ec08377a85c97c3464048652f8015ac5ec0eeff88cb96c34640fbdef0cc15ac5ec030c104c996c34640601a2bd615ac5ec053639d8598c3464036f405e316ac5ec0c4a8b57a98c3464024b726dd16ac5ec07d72b96697c34640d630e82917ac5ec0e8b2e26597c3464065bdbd1017ac5ec061ad35ef93c3464009432e8210ac5ec0378aac3594c346405137ab9910ac5ec0354af2b798c346403e25427e11ac5ec0d00eb8ae98c34640629f008a11ac5ec0f86d88f19ac3464092b06f2711ac5ec0e02bbaf59ac34640
  bbox:
  - -122.6889138
  - 45.5279521
  - -122.6885076
  - 45.5281997
  index_anchor_offset_m: 12.21
---

# 80003360 — Campbell Townhouses

1705--1719 NW Irving St. and 715--719 17th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d585c3ee-43a9-4e1f-9bc3-900adeb6cfc1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003360.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unit-by-unit sunburst/tin detail simplified; L complex footprint retained
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003360 Campbell Townhouses — REVIEW**

Status: **publishable**

Evidence: Text+photos six brick units porches/bays/arches.

Iteration (render1 -> render2, vs photos/text): Render1 flat roof filled L court; segmented slabs. Render2 vs photos.

Gaps: Sunburst detail simplified.

Script: `pipeline/manual/80003360.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
