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
lon: -109.4333463
lat: 47.065309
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
  quality_note: 'No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md). Status field (finished/held) is not a quality verdict.'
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
