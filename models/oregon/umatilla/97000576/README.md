---
nrhp_ref: '97000576'
nrhp_refs_all:
- '97000576'
name: Clarke, William J. and Lodema, House
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 203 NW. Despain Ave.
gers_id: ce4dac11-b0d8-4aef-9080-8ef1db9d9867
status: finished
publishable: true
held_reason: null
lon: -118.78945722
lat: 45.6748727
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000576
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read
    from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/97000576.py
model_file: models/oregon/umatilla/models-by-gers/ce4dac11-b0d8-4aef-9080-8ef1db9d9867.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78945722
  lat: 45.6748727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000000f3fa48485b25dc0225cb7f75fd646400f3fa48485b25dc0084ac09e65d64640fc0ffae387b25dc0084ac09e65d64640fc0ffae387b25dc0225cb7f75fd646400f3fa48485b25dc0225cb7f75fd64640
  bbox:
  - -118.7895441
  - 45.6748037
  - -118.7893993
  - 45.6749762
  index_anchor_offset_m: 2.22
---

# 97000576 — Clarke, William J. and Lodema, House

203 NW. Despain Ave., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `ce4dac11-b0d8-4aef-9080-8ef1db9d9867`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000576.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000576 — Clarke, William J. and Lodema, House, Pendleton**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Craftsman bungalow irregular plan side gable+front gable dormer,narrow cedar siding,brick porch piers/chimney lattice,projecting beam ends,55 windows leaded,photo S front
Model: eave 6.4 m, total 9.6 m; GERS ce4dac11-b0d8-4aef-9080-8ef1db9d9867; Overture footprint area 217 m2, queue height 5.250002384185791, floors None, match score 79.7. Bespoke features in script: porch_front(b,FRONT,0.66,2.0,3.2,4);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/97000576.py; models/oregon/by-gers/ce4dac11-b0d8-4aef-9080-8ef1db9d9867/model.gltf; models/oregon/by-gers/ce4dac11-b0d8-4aef-9080-8ef1db9d9867/metadata.json; render1; render2; 97000576-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: front porch widened/deepened on brick piers, front gable dormer pediment added (render plain box). Script pipeline/manual/97000576.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
