---
nrhp_ref: '77001097'
nrhp_refs_all:
- '77001097'
name: Baker Municipal Natatorium
state: oregon
county: Baker
county_slug: baker
city: Baker
address: 2470 Grove St.
gers_id: e449648e-a32b-4864-a654-83f1a1c21d81
status: finished
publishable: true
held_reason: null
lon: -117.8253161
lat: 44.7813776
eave_height_m: 7.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001097
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/77001097.py
model_file: models/oregon/baker/models-by-gers/e449648e-a32b-4864-a654-83f1a1c21d81.gltf
index: models/oregon/baker/index.yaml
---

# 77001097 — Baker Municipal Natatorium

2470 Grove St., Baker, Baker County, Oregon.

Status **finished**. GERS `e449648e-a32b-4864-a654-83f1a1c21d81`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Overture heightM 7.08 treated as eave-ish; ridge/caps from 2-story text+photo proportions (labelled inference)
- Render1: roof slabs read too pale/shallow, caps floated, portal triangle misplaced - darkened/steepened roofs, brick caps, portal triangle in west plane. South 1-story unit modelled as shed-roof strip on stem south edge; exact depth inferred from footprint step

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001097 Baker Municipal Natatorium — REVIEW**

Status: **publishable**

Evidence: Text+Photos cache read/viewed. Cruciform brick, west triangular portal/double piazza, cross gables, paired bays/piers, belt course, circular vents, south 1-story unit.

Iteration (render1 -> render2, vs photo): Render1 roofs pale/shallow, caps floated, portal triangle misplaced -> darkened/steepened roofs, brick caps, portal in west plane. Render2 vs NW/west photos: reads as brick natatorium.

Gaps/held: Overture height treated as eave; south unit depth inferred from footprint step.

Script: `pipeline/manual/77001097.py` · Renders: render1, render2

### Independent review — iteration 3
Reviewer did not sculpt. Read cache Text, viewed Photos and render2, fixed largest discrepancies in `pipeline/manual/77001097.py`, reran argument `3`, viewed render3.
Status: **publishable** (held preserved: False)
Fixes: Portal boxes had sx/sy swapped (thin fin instead of 5.6m-wide west portal/doors/rail) - corrected; main 2-story walls/bands now exclude 1-story south strip, modelled as brick box+shed roof+coping with lower-tier windows only and no full-height piers (text: 20ft-wide single-story unit length of stem).
Remaining: Roof intersection painter artifacts render-only; south unit depth from footprint step; Overture height as eave.
Renders: render1, render2, render3
