---
nrhp_ref: '84002931'
nrhp_refs_all:
- '84002931'
name: Burnap-Rickard House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 518 SW 3rd St.
gers_id: 1cdcdc08-4907-45fe-8ea7-ea7f5fb1b149
status: finished
publishable: true
held_reason: null
lon: -123.26341285294117
lat: 44.56004880588235
eave_height_m: 6.7
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002931.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002931.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002931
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
source_script: pipeline/manual/84002931.py
model_file: models/oregon/benton/models-by-gers/1cdcdc08-4907-45fe-8ea7-ea7f5fb1b149.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26341285294117
  lat: 44.56004880588235
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000d2e5cde1dad05ec08fa7e507ae4746401ff9de3adad05ec018d3a7b0ad474640ea72ef86d9d05ec0cf76966ab04746403dcd6ed2d9d05ec023a30392b047464043d25dc8d9d05ec076cf70b9b04746400c851964dcd05ec07ba01518b2474640c5beae70dcd05ec02e7997e6b1474640b927fededcd05ec04c1c7920b2474640957c9175ddd05ec0d0be4ddaaf4746408f047525ddd05ec0be535cb0af4746409b3c6535ddd05ec0b8f24872af47464042f4ff05ddd05ec0477f1e59af474640e2ebc616ddd05ec0ee1fb017af47464006240626dcd05ec0241f0599ae474640838a0519dcd05ec006065acbae4746406089acdadad05ec054196b24ae474640d2e5cde1dad05ec08fa7e507ae474640
  bbox:
  - -123.2635168
  - 44.5599881
  - -123.2632768
  - 44.5601235
  index_anchor_offset_m: 2.0
---

# 84002931 — Burnap-Rickard House

518 SW 3rd St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `1cdcdc08-4907-45fe-8ea7-ea7f5fb1b149`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002931.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Garage excluded; bracket detail simplified
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002931 Burnap-Rickard House — REVIEW**

Status: **publishable**

Evidence: Text+photos Bungalow transverse gables, hip porch, bays, chimney.

Iteration (render1 -> render2, vs photos/text): Render1 cross-gable blank/oversized; lowered, AZ changed. Render2 vs photo.

Gaps: Garage excluded.

Script: `pipeline/manual/84002931.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
