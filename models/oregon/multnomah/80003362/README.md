---
nrhp_ref: '80003362'
nrhp_refs_all:
- '80003362'
name: Couch Family Investment Development
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1721--1735 NW Irving St. and 718 NW 18th St.
gers_id: 6b20af1a-96b4-405f-b464-cd5da0ce9dfb
status: held
publishable: false
held_reason: Footprint covers only one of four Couch/Irving ensemble houses; partial match
lon: -122.6891888
lat: 45.5281462
eave_height_m: 7.1
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003362
quality:
  verdict: held
  held_reason: Footprint covers only one of four Couch/Irving ensemble houses; partial match
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 145 m2 vs four 26x45ft houses
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/80003362.py
model_file: models/oregon/multnomah/models-by-gers/6b20af1a-96b4-405f-b464-cd5da0ce9dfb.gltf
index: models/oregon/multnomah/index.yaml
---

# 80003362 — Couch Family Investment Development

1721--1735 NW Irving St. and 718 NW 18th St., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint covers only one of four Couch/Irving ensemble houses; partial match. GERS `6b20af1a-96b4-405f-b464-cd5da0ce9dfb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003362.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

145 m2 vs four 26x45ft houses

## Gaps

- HELD: 145m2 footprint covers about one of four houses; modelled one intact house only
- Render1->2 iteration in REVIEW.md

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003362 Couch Family Investment Development — REVIEW**

Status: **held**

Evidence: Text+photos four-house ensemble; footprint one house.

Iteration (render1 -> render2, vs photos/text): Render1 cross volume high; lowered held render2.

Gaps: Held partial ensemble.

Script: `pipeline/manual/80003362.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.
