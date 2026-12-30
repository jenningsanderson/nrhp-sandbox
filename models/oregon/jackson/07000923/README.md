---
nrhp_ref: 07000923
nrhp_refs_all:
- 07000923
name: Cooley--Neff Warehouse
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 340 N. Fir St.
gers_id: 0fe7bc89-da93-4eeb-8c00-8fd7390a74cf
status: held
publishable: false
held_reason: Footprint 2189 m2 vs nomination 75x170 ft (~1185 m2); merged/oversize, needs rematch
lon: -122.876785
lat: 42.3287971
eave_height_m: 7.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000923
quality:
  verdict: held
  held_reason: Footprint 2189 m2 vs nomination 75x170 ft (~1185 m2); merged/oversize, needs rematch
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: 2189 vs ~1185 m2
  gaps_count: 2
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07000923.py
model_file: models/oregon/jackson/models-by-gers/0fe7bc89-da93-4eeb-8c00-8fd7390a74cf.gltf
index: models/oregon/jackson/index.yaml
---

# 07000923 — Cooley--Neff Warehouse

340 N. Fir St., Medford, Jackson County, Oregon.

Status **held** — held: Footprint 2189 m2 vs nomination 75x170 ft (~1185 m2); merged/oversize, needs rematch. GERS `0fe7bc89-da93-4eeb-8c00-8fd7390a74cf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000923.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

2189 vs ~1185 m2

## Gaps

- HELD: footprint 2189m2 vs text 1185m2 merges adjacent structures; modelled at text dimensions
- Render1->2 iteration in REVIEW.md

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000923 Cooley-Neff Warehouse — REVIEW**

Status: **held**

Evidence: Text+photos Spanish Revival warehouse 75x170ft; footprint oversize.

Iteration (render1 -> render2, vs photos/text): Render1 retained held render2 at text dims.

Gaps: Held merged footprint.

Script: `pipeline/manual/07000923.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **held**.
