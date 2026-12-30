---
nrhp_ref: '100008328'
nrhp_refs_all:
- '100008328'
name: Dallas Cinema
state: oregon
county: Polk
county_slug: polk
city: Dallas
address: 166 SE Mill St.
gers_id: 774fa818-1b24-44b7-8b18-fb72041661d6
status: finished
publishable: true
held_reason: null
lon: -123.3157907
lat: 44.9218317875
eave_height_m: 8.6
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008328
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
source_script: pipeline/manual/100008328.py
model_file: models/oregon/polk/models-by-gers/774fa818-1b24-44b7-8b18-fb72041661d6.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.3157907
  lat: 44.9218317875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000db0aabc230d45ec09a1ab2cb01764640adc66d8f39d45ec0588748f201764640a1a5869139d45ec0718797f1007646401e238f9639d45ec0e91f8ebffe75464001e2091838d45ec0d7e2aeb9fe7546404edb752538d45ec03f08b76bf87546409a6038d730d45ec02898d64bf8754640db0aabc230d45ec09a1ab2cb01764640
  bbox:
  - -123.3160149
  - 44.9216399
  - -123.3154761
  - 44.9219344
  index_anchor_offset_m: 12.32
---

# 100008328 — Dallas Cinema

166 SE Mill St., Dallas, Polk County, Oregon.

Status **finished**. GERS `774fa818-1b24-44b7-8b18-fb72041661d6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100008328.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Nomination not digitized; marquee lettering omitted, auditorium volume from footprint
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100008328 Dallas Cinema — REVIEW**

Status: **publishable**

Evidence: SUBSTITUTE commercial block Art Moderne marquee box office.

Iteration (render1 -> render2, vs photos/text): Render1 marquee small; enlarged/AZ. Render2 vs substitute.

Gaps: Nomination not digitized; lettering omitted.

Script: `pipeline/manual/100008328.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
