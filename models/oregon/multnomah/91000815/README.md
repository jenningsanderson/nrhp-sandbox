---
nrhp_ref: '91000815'
nrhp_refs_all:
- '91000815'
name: Chamberlain, George Earle, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1927 NE. Tillamook St.
gers_id: 2db8f08d-743e-48ae-b367-7b12670156a5
status: finished
publishable: true
held_reason: null
lon: -122.64601289999999
lat: 45.537760514285715
eave_height_m: 6.8
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000815.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000815.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000815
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
source_script: pipeline/manual/91000815.py
model_file: models/oregon/multnomah/models-by-gers/2db8f08d-743e-48ae-b367-7b12670156a5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64601289999999
  lat: 45.537760514285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000027b1b50856a95ec03978cb7ad6c446404fdc3bb459a95ec07a394778d6c446404fdc3bb459a95ec093c3cce3d5c446406ddb41365aa95ec093c3cce3d5c44640d81b6b355aa95ec0ff6b8a11d3c4464092f1de0756a95ec0beaa0e14d3c4464027b1b50856a95ec03978cb7ad6c44640
  bbox:
  - -122.6461311
  - 45.5376913
  - -122.6458759
  - 45.5377954
  index_anchor_offset_m: 2.97
---

# 91000815 — Chamberlain, George Earle, House

1927 NE. Tillamook St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2db8f08d-743e-48ae-b367-7b12670156a5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000815.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Gambrel as two-pitch gables; porch history simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000815 George Earle Chamberlain House — REVIEW**

Status: **publishable**

Evidence: Text+photos gambrel dormers east hip west sleeping porch.

Iteration (render1 -> render2, vs photos/text): Render1 gable triangles wrong tone; corrected. Render2 south vs photo.

Gaps: Gambrel two-pitch approximation.

Script: `pipeline/manual/91000815.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
