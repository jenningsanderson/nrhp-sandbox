---
nrhp_ref: '93000926'
nrhp_refs_all:
- '93000926'
name: Walla Walla Valley Traction Company Passenger Station and Powerhouse
state: oregon
county: Umatilla
county_slug: umatilla
city: Milton-Freewater
address: 403 Robbins St.
gers_id: 9cd9000d-da25-480e-9c4f-09021d2b43d5
status: finished
publishable: true
held_reason: null
lon: -118.39616298888889
lat: 45.94052564444444
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000926
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; substitute source viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000926.py
model_file: models/oregon/umatilla/models-by-gers/9cd9000d-da25-480e-9c4f-09021d2b43d5.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.39616298888889
  lat: 45.94052564444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e983c0255b995dc0ea8c391966f84640a15bf9765c995dc0fbc9181f66f8464077f354875c995dc07013a4085ff846406d54a70359995dc064dbb3f85ef846406738affb58995dc0685e697462f846402becb3145a995dc0e5db717962f84640370d9b125a995dc032175d8363f84640fbc09f2b5b995dc0af94658863f84640e983c0255b995dc0ea8c391966f84640
  bbox:
  - -118.3962725
  - 45.9403983
  - -118.3960561
  - 45.9406165
  index_anchor_offset_m: 2.65
---

# 93000926 — Walla Walla Valley Traction Company Passenger Station and Powerhouse

403 Robbins St., Milton-Freewater, Umatilla County, Oregon.

Status **finished**. GERS `9cd9000d-da25-480e-9c4f-09021d2b43d5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000926.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour
- SUBSTITUTE source labelled; nomination not digitized at NPS

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; substitute source viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000926 — Walla Walla Valley Traction Company Passenger Station and Powerhouse, Milton-Freewater**

Verdict: publishable
Source: SUBSTITUTE source labelled (nomination not digitized at NPS); substitute description/photo read and viewed
Evidence: SUBSTITUTE nomination not digitized: Commons photo 2st red brick main block hipped roof central dormer/cupola,1st brick wing,regular sash/doors,wedge plan per trolley history
Model: eave 7.4 m, total 10.2 m; GERS 9cd9000d-da25-480e-9c4f-09021d2b43d5; Overture footprint area 292 m2, queue height 4.836040019989014, floors None, match score 55.0. Bespoke features in script: dormers_front(b,FRONT,1,EAVE,TOTAL);porch_front(b,FRONT,0.35,1.4,3.0,2)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Substitute source, not nomination-photo reviewed. Separate reviewer follows.
Files: pipeline/manual/93000926.py; models/oregon/by-gers/9cd9000d-da25-480e-9c4f-09021d2b43d5/model.gltf; models/oregon/by-gers/9cd9000d-da25-480e-9c4f-09021d2b43d5/metadata.json; render1; render2; 93000926-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; substitute source viewed; render2 compared against photo/text.
Largest discrepancy fix: substitute Commons evidence: central dormer enlarged to cupola with conical cap; storey band added (dormer was token). Script pipeline/manual/93000926.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
