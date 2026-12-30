---
nrhp_ref: '91000046'
nrhp_refs_all:
- '91000046'
name: Gold Hill High School
state: oregon
county: Jackson
county_slug: jackson
city: Gold Hill
address: 806 6th Ave.
gers_id: 399ba829-970f-47b2-8bda-4a62e2c1de4d
status: held
publishable: false
held_reason: HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination
  L-plan is ~93x92ft, single volume misrepresents complex
lon: -123.0547605
lat: 42.4345454
eave_height_m: 11.5
total_height_m: 12.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000046.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000046.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000046
quality:
  verdict: held
  held_reason: HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination
    L-plan is ~93x92ft, single volume misrepresents complex
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination
    L-plan is ~93x92ft, single volume misrepresents complex
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 3223m2/94x69m merges school with gymnasium/bus
    barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex | Verdict: held
    confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/91000046.py
model_file: models/oregon/jackson/models-by-gers/399ba829-970f-47b2-8bda-4a62e2c1de4d.gltf
index: models/oregon/jackson/index.yaml
---

# 91000046 — Gold Hill High School

806 6th Ave., Gold Hill, Jackson County, Oregon.

Status **held** — held: HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex. GERS `399ba829-970f-47b2-8bda-4a62e2c1de4d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000046.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000046 — Gold Hill High School, Gold Hill**

Verdict: held — HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st Beaux Arts brick+stucco on high concrete basement L-plan 93x92ft,boxed Colonial front portico,tall classroom windows,photo S front
Model: eave 11.5 m, total 12.5 m; GERS 399ba829-970f-47b2-8bda-4a62e2c1de4d; Overture footprint area 3241 m2, queue height 5.665475368499756, floors None, match score 55.0. Bespoke features in script: columns_front(b,FRONT,4,7.5,2.2,0.34);pediment_front(b,FRONT,11.5,13.4,0.36,1.8);band(b,0,2.6,'stone',0.1)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000046.py; models/oregon/by-gers/399ba829-970f-47b2-8bda-4a62e2c1de4d/model.gltf; models/oregon/by-gers/399ba829-970f-47b2-8bda-4a62e2c1de4d/metadata.json; render1; render2; 91000046-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: held confirmed (footprint merges gym/bus barn); high white basement band and wider boxed portico pediment per S photo. Script pipeline/manual/91000046.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
Held reason retained: HELD footprint 3223m2/94x69m merges school with gymnasium/bus barn additions; nomination L-plan is ~93x92ft, single volume misrepresents complex
