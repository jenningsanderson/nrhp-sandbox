---
nrhp_ref: 03001478
nrhp_refs_all:
- 03001478
name: Schmidt, Claus and Hannchen, House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 508 SW 5th
gers_id: 88ae6bea-8dbe-4d60-898c-c270a86ad850
status: finished
publishable: true
held_reason: null
lon: -123.3299932
lat: 42.437123699999994
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001478.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001478.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001478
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
source_script: pipeline/manual/03001478.py
model_file: models/oregon/josephine/models-by-gers/88ae6bea-8dbe-4d60-898c-c270a86ad850.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.3299932
  lat: 42.437123699999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000d8b8fe5d1fd55ec0acf2f395f63745400d9b125a20d55ec090190346f23745402cd1feac1ed55ec0e403f170f1374540cd83aa871ed55ec0d7b15b15f2374540cd1319671dd55ec06db9e985f1374540c2dec4901cd55ec094e46f31f5374540d8b8fe5d1fd55ec0acf2f395f6374540
  bbox:
  - -123.3300996
  - 42.4370557
  - -123.3298685
  - 42.4372127
  index_anchor_offset_m: 0.78
---

# 03001478 — Schmidt, Claus and Hannchen, House

508 SW 5th, Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `88ae6bea-8dbe-4d60-898c-c270a86ad850`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001478.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03001478 — Schmidt, Claus and Hannchen, House, Grants Pass**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Craftsman vernacular brick 1st (1901 30ft square hip originally) wood-shingle 2nd added 1910,wide front porch exposed rafters low gable wide eaves,bay window,multi-pane,photo front/brick detail
Model: eave 6.6 m, total 9.8 m; GERS 88ae6bea-8dbe-4d60-898c-c270a86ad850; Overture footprint area 215 m2, queue height 5.702324390411377, floors None, match score 79.6. Bespoke features in script: porch_front(b,FRONT,0.62,2.0,3.2,4);bay_front(b,FRONT,1,3.4,0.28,2.4);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/03001478.py; models/oregon/by-gers/88ae6bea-8dbe-4d60-898c-c270a86ad850/model.gltf; models/oregon/by-gers/88ae6bea-8dbe-4d60-898c-c270a86ad850/metadata.json; render1; render2; 03001478-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: wood-shingle upper storey band over brick ground floor added (render all-brick); porch/bay enlarged. Script pipeline/manual/03001478.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
