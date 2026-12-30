---
nrhp_ref: '93000020'
nrhp_refs_all:
- '93000020'
name: Smith, Walter V., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1943 SW. Montgomery Dr.
gers_id: d580960f-f90a-41de-856b-02abed81d3b1
status: finished
publishable: true
held_reason: null
lon: -122.69861259473684
lat: 45.51356111578948
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000020.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000020.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000020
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
source_script: pipeline/manual/93000020.py
model_file: models/oregon/multnomah/models-by-gers/d580960f-f90a-41de-856b-02abed81d3b1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69861259473684
  lat: 45.51356111578948
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000013000000dae731cab3ac5ec069dc4026bec14640561ae725b5ac5ec0ec4493d5bec14640e58fb3fab4ac5ec015aa9b8bbfc146405b30a7bab6ac5ec0c1bfad60c0c146401927744db7ac5ec06fe12f1cbec14640d7344af2b7ac5ec093b71270bec1464090e10c59b8ac5ec0ed9282b8bcc1464037829e17b8ac5ec0f3695f8abcc1464084ee377fb8ac5ec09a6c4d04bbc14640313894ebb7ac5ec0125b30a7bac14640317daf21b8ac5ec07782fdd7b9c14640c71748abb5ac5ec03c56dfafb8c146404450357ab5ac5ec066bbe765b9c146406e45ac0fb5ac5ec0f519ab28b9c14640e5057d8eb4ac5ec0d684fe53bbc1464003d770ecb4ac5ec03bee4a81bbc14640bbb4e1b0b4ac5ec0463aa869bcc146409ecce440b4ac5ec0d5986b2cbcc14640dae731cab3ac5ec069dc4026bec14640
  bbox:
  - -122.6987608
  - 45.5134487
  - -122.6984735
  - 45.5136834
  index_anchor_offset_m: 0.51
---

# 93000020 — Smith, Walter V., House

1943 SW. Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d580960f-f90a-41de-856b-02abed81d3b1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000020.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000020 — Smith, Walter V., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2-3st Bungalow/Craftsman shingle double front gables heavy bargeboards steep roof wide eaves brackets,half-timber gable ends,bracketed bays casements leaded transoms,elaborate chimneys,photo E/W
Model: eave 7.2 m, total 11.2 m; GERS d580960f-f90a-41de-856b-02abed81d3b1; Overture footprint area 359 m2, queue height 8.9, floors 3, match score 79.6. Bespoke features in script: dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.72,2.6);chimneys(b,2,TOTAL+0.4);porch_front(b,FRONT,0.36,1.7,3.3,3)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/93000020.py; models/oregon/by-gers/d580960f-f90a-41de-856b-02abed81d3b1/model.gltf; models/oregon/by-gers/d580960f-f90a-41de-856b-02abed81d3b1/metadata.json; render1; render2; 93000020-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: double front gable pediment added, elaborate chimneys raised (render plain shingle block, double gables lost). Script pipeline/manual/93000020.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
