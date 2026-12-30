---
nrhp_ref: '91000067'
nrhp_refs_all:
- '91000067'
name: Bretnor Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 931 NW Twentieth Ave.
gers_id: f3f81889-9386-4bb0-86e3-dc15249a3fcd
status: finished
publishable: true
held_reason: null
lon: -122.69290171818183
lat: 45.52972838181818
eave_height_m: 15.2
total_height_m: 15.319999999999999
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000067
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
source_script: pipeline/manual/91000067.py
model_file: models/oregon/multnomah/models-by-gers/f3f81889-9386-4bb0-86e3-dc15249a3fcd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69290171818183
  lat: 45.52972838181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000d272a0875aac5ec05baf8e88cec34640d8778f7d5aac5ec00e6036a6ccc3464032c62c2059ac5ec0f11879b4ccc3464026a5452259ac5ec0792a9611cdc34640f7297dd756ac5ec0c11e1329cdc346406e8b8dd456ac5ec0d3a3a99eccc34640c31f8f2a54ac5ec0025658baccc346406a334e4354ac5ec0a7406667d1c34640ef2c8bd35aac5ec08fa27323d1c34640961238c85aac5ec05534d6fecec34640d272a0875aac5ec05baf8e88cec34640
  bbox:
  - -122.6930436
  - 45.529682
  - -122.6926371
  - 45.529828
  index_anchor_offset_m: 8.01
---

# 91000067 — Bretnor Apartments

931 NW Twentieth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f3f81889-9386-4bb0-86e3-dc15249a3fcd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000067.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bay polygonal facets simplified; header-brick spandrel pattern omitted
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000067 Bretnor Apartments — REVIEW**

Status: **publishable**

Evidence: Neo-Georgian clinker brick 4st, polygonal bays, quoins/belts, east entry.

Iteration (render1 -> render2, vs photos/text): Render1 viewed south; AZ north. Render2 bays/cornice vs north photo.

Gaps: Bay facets simplified.

Script: `pipeline/manual/91000067.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
