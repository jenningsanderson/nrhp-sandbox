---
nrhp_ref: '07000465'
nrhp_refs_all:
- '07000465'
name: Hogeland, Abraham and Mary Walton, House
state: montana
county: Fergus
county_slug: fergus
city: Lewistown
address: 620 W. Montana St.
gers_id: 81b74d7e-cea0-4df5-8bd1-d0e531c031e2
status: finished
publishable: true
held_reason: null
lon: -109.43334333333333
lat: 47.06533133333333
eave_height_m: 3.98
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000465.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000465.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000465
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: Footprint merges main house + narrow kitchen extension + non-contributing garage
    at north corner; decomposed in uv (main u-7.43..3.96 v-8.01..3.81, kitchen u0.7..3.93 v3.81..9.18,
    garage u3.93..8.09 v1.25..9.18) and garage modelled+flagged non-contributing. Overture ML height 3.98m
    rejected vs two-story text.
  gaps_count: 6
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/07000465.py
model_file: models/montana/fergus/models-by-gers/81b74d7e-cea0-4df5-8bd1-d0e531c031e2.gltf
index: models/montana/fergus/index.yaml
anchor:
  lon: -109.43334333333333
  lat: 47.06533133333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000009000000ed7e15e0bb5b5bc0dbdd03745f88474022a64412bd5b5bc0dc114e0b5e8847406a865451bc5b5bc0bf2cedd45c884740c95a43a9bd5b5bc0aef545425b88474047b071fdbb5b5bc0c1c8cb9a58884740e21e4b1fba5b5bc04930d5cc5a88474088b9a46abb5b5bc08fa850dd5c884740594fadbeba5b5bc0e8bf07af5d884740ed7e15e0bb5b5bc0dbdd03745f884740
  bbox:
  - -109.433451
  - 47.065204
  - -109.433235
  - 47.065413
  index_anchor_offset_m: 2.48
---

# 07000465 — Hogeland, Abraham and Mary Walton, House

620 W. Montana St., Lewistown, Fergus County, Montana.

Status **finished**. GERS `81b74d7e-cea0-4df5-8bd1-d0e531c031e2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000465.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- The L-shaped building features an intersecting gable roof
- gable-front and wing, two-story plan
- Wood clapboard, original to the residence, covers the exterior walls
- The home faces southeast onto West Montana Street
- shed roof between the first and second stories shelters the porch area within the ell
- rectangular, hipped bay window

## Footprint mismatch

Footprint merges main house + narrow kitchen extension + non-contributing garage at north corner; decomposed in uv (main u-7.43..3.96 v-8.01..3.81, kitchen u0.7..3.93 v3.81..9.18, garage u3.93..8.09 v1.25..9.18) and garage modelled+flagged non-contributing. Overture ML height 3.98m rejected vs two-story text.

## Gaps

- TEXT-ONLY: Photos PDF p.1 is NPS not-digitized placeholder; no photo verification possible
- Colour unknown (no photo); pale clapboard inferred
- Heights estimated from two stories + ten-foot ceilings; eave 6.3m ridge 9.1m, Overture ML 3.98m rejected
- Intersecting-gable valley geometry approximated by overlapping roof planes
- Garage is non-contributing but footprint-merged; modelled and flagged, coordinator may drop it
- Asbestos-shingle vs clapboard elevation distinction not modelled (single wall material)

## Judge / review summary

_No judge/review summary recorded in index.yaml._
