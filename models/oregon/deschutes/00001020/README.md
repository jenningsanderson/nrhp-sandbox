---
nrhp_ref: '00001020'
nrhp_refs_all:
- '00001020'
name: Congress Apartments
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 221,223,225,227,229 NW Congress St.
gers_id: 2da24241-de34-479d-b7ee-09d65d064896
status: finished
publishable: true
held_reason: null
lon: -121.32248936363636
lat: 44.055195181818185
eave_height_m: 4.55
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001020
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
source_script: pipeline/manual/00001020.py
model_file: models/oregon/deschutes/models-by-gers/2da24241-de34-479d-b7ee-09d65d064896.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.32248936363636
  lat: 44.055195181818185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000ab21718fa5545ec0fe9aac510f074640f3e7db82a5545ec0c4d0eae40c074640ca880b40a3545ec0354415fe0c0746406b80d250a3545ec0c8258e3c1007464048f8dedfa0545ec03999b85510074640ba6b09f9a0545ec096d1c8e715074640952d9276a3545ec0245e9ece150746400c789961a3545ec0158f8b6a11074640350bb43ba4545ec04513286211074640658f5033a4545ec09f9273620f074640ab21718fa5545ec0fe9aac510f074640
  bbox:
  - -121.322605
  - 44.055081
  - -121.322319
  - 44.055356
  index_anchor_offset_m: 6.92
---

# 00001020 — Congress Apartments

221,223,225,227,229 NW Congress St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `2da24241-de34-479d-b7ee-09d65d064896`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001020.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Sign text omitted as recess panel
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00001020 Congress Apartments — REVIEW**

Status: **publishable**

Evidence: Text+photos Craftsman brick stoops stepped parapet rear porch.

Iteration (render1 -> render2, vs photos/text): Render1 parapet weak; raised. Render2 east vs photo.

Gaps: Sign text omitted.

Script: `pipeline/manual/00001020.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
