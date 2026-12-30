---
nrhp_ref: '91000143'
nrhp_refs_all:
- '91000143'
name: Ball--Ehrman House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2040 SW. Laurel St.
gers_id: 2012eda3-ac9d-4299-8905-5b8c0015bb48
status: finished
publishable: true
held_reason: null
lon: -122.6992212
lat: 45.51052727272727
eave_height_m: 5.1
total_height_m: 9.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000143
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
source_script: pipeline/manual/91000143.py
model_file: models/oregon/multnomah/models-by-gers/2012eda3-ac9d-4299-8905-5b8c0015bb48.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6992212
  lat: 45.51052727272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000045bea662beac5ec0de23f66459c14640516c6006beac5ec0f5317ac95ac146409c3c1ba8c2ac5ec0cac0012d5dc14640905db3a6c3ac5ec09701672959c14640c7ef1241c1ac5ec0261eabef57c14640e4a9fd8cc1ac5ec0fd2e6ccd56c14640510a044bbfac5ec09983a0a355c14640ceb8baadbeac5ec09791d50858c14640b0575870bfac5ec0971b0c7558c146401520651fbfac5ec03db665c059c1464045bea662beac5ec0de23f66459c14640
  bbox:
  - -122.6994416
  - 45.510426
  - -122.6990982
  - 45.510656
  index_anchor_offset_m: 6.61
---

# 91000143 — Ball--Ehrman House

2040 SW. Laurel St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2012eda3-ac9d-4299-8905-5b8c0015bb48`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000143.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Render1: east sweep read as huge wing, dormers misplaced - shrank sweep, east dormers to east end, view north front. Rolled eave approximated by 2-segment slope profile; ivy not modelled; east patio recess shown as sweep-down roof plane
- Garage SE is second contributing building outside footprint, not modelled

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000143 Ball-Ehrman House — REVIEW**

Status: **publishable**

Evidence: Text+Photos cache read/viewed. English Cottage stucco, rolled-eave clipped-gable thatch roof, end gables, north porch, south bay, dormers, 3 chimneys w/ pots.

Iteration (render1 -> render2, vs photo): Render1 east sweep huge/dormers misplaced/roof mis-centred on footprint -> shrank sweep, east dormers to east end, re-centred roof on U/V footprint extent. Render2 vs north/west photos: steep rolled roof + porch + chimney read.

Gaps/held: Rolled eave 2-segment profile; ivy omitted; garage separate contributing outside footprint.

Script: `pipeline/manual/91000143.py` · Renders: render1, render2

### Independent review — iteration 3
Reviewer did not sculpt. Read cache Text, viewed Photos and render2, fixed largest discrepancies in `pipeline/manual/91000143.py`, reran argument `3`, viewed render3.
Status: **publishable** (held preserved: False)
Fixes: Rolled-eave roof pulled to wall line and shortened (eave v8.7, u+/-10.9) with clipped-gable caps realigned - disjoint roof planes/gable hole in render2 closed; chimneys slimmed; north porch widened with thicker posts; semicircular south bay windows added.
Remaining: Rolled eave 2-segment profile; ivy omitted; east patio sweep simplified; garage separate contributing outside footprint.
Renders: render1, render2, render3
