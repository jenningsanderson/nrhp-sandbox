---
nrhp_ref: '97000130'
nrhp_refs_all:
- '97000130'
name: Crook, Charles, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6127 N. Williams Ave.
gers_id: 0d534405-2414-4454-a268-2bb425f95cc0
status: finished
publishable: true
held_reason: null
lon: -122.66719479999999
lat: 45.56730528
eave_height_m: 7.3
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000130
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
source_script: pipeline/manual/97000130.py
model_file: models/oregon/multnomah/models-by-gers/0d534405-2414-4454-a268-2bb425f95cc0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66719479999999
  lat: 45.56730528
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003edbb463b4aa5ec01b86ea419cc84640c90f4bb9b1aa5ec033c8b83d9cc846400ad1c6b6b1aa5ec03dc626439fc846404afc9b61b4aa5ec0268458479fc846403edbb463b4aa5ec01b86ea419cc84640
  bbox:
  - -122.6672601
  - 45.5672681
  - -122.6670968
  - 45.5673608
  index_anchor_offset_m: 1.62
---

# 97000130 — Crook, Charles, House

6127 N. Williams Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0d534405-2414-4454-a268-2bb425f95cc0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000130.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Asymmetry simplified to footprint mass
- Render1->2 iteration in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000130 Charles Crook House — REVIEW**

Status: **publishable**

Evidence: Text+photos Queen Anne cross-gable east porch.

Iteration (render1 -> render2, vs photos/text): Render1 matched photo massing; retained render2.

Gaps: Asymmetry simplified.

Script: `pipeline/manual/97000130.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
