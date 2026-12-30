---
nrhp_ref: '91001553'
nrhp_refs_all:
- '91001553'
name: Brown Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 807 SW. Fourteenth Ave.
gers_id: f90ab17b-c0b0-42a3-8e50-b0d033a69587
status: finished
publishable: true
held_reason: null
lon: -122.68695236363637
lat: 45.520292963636365
eave_height_m: 16.4
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001553.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001553.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001553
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
source_script: pipeline/manual/91001553.py
model_file: models/oregon/multnomah/models-by-gers/f90ab17b-c0b0-42a3-8e50-b0d033a69587.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68695236363637
  lat: 45.520292963636365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000a70de25ef4ab5ec0827170e998c24640a7cb6262f3ab5ec0f16261889cc2464027953a12f9ab5ec09c58969e9fc246404aef1b5ffbab5ec0b3cd323097c24640444c8924faab5ec06c216d8896c246408cfbea05faab5ec0d6ebccf396c2464041594288f5ab5ec0d8dd978e94c24640c4c7ccaaf4ab5ec0b2857bc097c2464022516859f7ab5ec0be89213999c24640341b1a05f7ab5ec064f668609ac24640a70de25ef4ab5ec0827170e998c24640
  bbox:
  - -122.6872175
  - 45.5201586
  - -122.68673
  - 45.5204962
  index_anchor_offset_m: 9.45
---

# 91001553 — Brown Apartments

807 SW. Fourteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f90ab17b-c0b0-42a3-8e50-b0d033a69587`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001553.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Volumes rooted in rotated U footprint (approx. wing widths); garland friezes simplified to entablature bands
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001553 Brown Apartments — REVIEW**

Status: **publishable**

Evidence: American Renaissance U court east, oriel stacks, belt courses, portal.

Iteration (render1 -> render2, vs photos/text): Render1 court hidden; AZ east. Render2 wings/oriels vs photo.

Gaps: Wing widths approximated in rotated U.

Script: `pipeline/manual/91001553.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
