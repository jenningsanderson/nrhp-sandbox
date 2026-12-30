---
nrhp_ref: '74001700'
nrhp_refs_all:
- '74001700'
name: Bush, Asahel, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 600 Mission St., SE
gers_id: fba88d48-aad2-4c52-a75f-eb35a0701a0b
status: finished
publishable: true
held_reason: null
lon: -123.039253
lat: 44.931410142857146
eave_height_m: 8.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001700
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
source_script: pipeline/manual/74001700.py
model_file: models/oregon/marion/models-by-gers/fba88d48-aad2-4c52-a75f-eb35a0701a0b.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.039253
  lat: 44.931410142857146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000ec0f392284c25ec00506ff113c7746408ceabead85c25ec0cceb8843367746401cf631d582c25ec0c7ecd1c0347746405eff644282c25ec07fd877ea36774640e10e2fe381c25ec008324cb73677464029aa23ec80c25ec0a1a2ea573a774640ec0f392284c25ec00506ff113c774640
  bbox:
  - -123.0394091
  - 44.9312974
  - -123.0391188
  - 44.9315207
  index_anchor_offset_m: 0.76
---

# 74001700 — Bush, Asahel, House

600 Mission St., SE, Salem, Marion County, Oregon.

Status **finished**. GERS `fba88d48-aad2-4c52-a75f-eb35a0701a0b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001700.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Interior-rich nomination; exterior bay/veranda placement from photo/footprint
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001700 Asahel Bush House — REVIEW**

Status: **publishable**

Evidence: Text+photo Italianate gables, segmental windows, bay, veranda.

Iteration (render1 -> render2, vs photos/text): Render1 cross volume high; lowered. Render2 vs photo.

Gaps: Bay/veranda placement approximate.

Script: `pipeline/manual/74001700.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
