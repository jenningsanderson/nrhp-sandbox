---
nrhp_ref: '00000061'
nrhp_refs_all:
- '00000061'
name: Bishopcroft of the Episcopal Diocese of Oregon
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1832 SW Elm St.
gers_id: 1298fe0a-a24a-4a49-bf42-55d990b87fe9
status: finished
publishable: true
held_reason: null
lon: -122.69774043157895
lat: 45.50951926842105
eave_height_m: 7.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000061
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
source_script: pipeline/manual/00000061.py
model_file: models/oregon/multnomah/models-by-gers/1298fe0a-a24a-4a49-bf42-55d990b87fe9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69774043157895
  lat: 45.50951926842105
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000130000009e567666a7ac5ec09bb7a0ad39c14640f1097ec0a8ac5ec0305dd2623ac14640d3c2c0cea8ac5ec0ad50a4fb39c14640fd9d9218a9ac5ec07dcc07043ac146406263038ea9ac5ec0b946150f39c146406e28c643a9ac5ec07e5c76e338c146407aeaecbfa9ac5ec0c6843d9237c1464026a77686a9ac5ec03dcf447d37c1464020d099b4a9ac5ec0de0ec3fd36c14640f2de07d6a7ac5ec08ba0d6d935c146405dac037ba7ac5ec0a386808d35c14640698b6b7ca6ac5ec01a75633035c146404c169c66a6ac5ec097aab4c535c146408143030ca6ac5ec062c5049035c146404c3041b2a5ac5ec0c0f5173037c1464028e494caa5ac5ec02b36412f37c1464022556f68a5ac5ec0fbab6cc438c1464033164d67a7ac5ec0716605d039c146409e567666a7ac5ec09bb7a0ad39c14640
  bbox:
  - -122.6978607
  - 45.5094357
  - -122.6975957
  - 45.5095943
  index_anchor_offset_m: 1.39
---

# 00000061 — Bishopcroft of the Episcopal Diocese of Oregon

1832 SW Elm St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1298fe0a-a24a-4a49-bf42-55d990b87fe9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000061.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000061 — Bishopcroft of the Episcopal Diocese of Oregon, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: Tudor Revival brick main floor half-timber 2nd/attic intersecting gables bargeboards,double gabled dormers,entrance portico brick buttresses,photo front gables
Model: eave 7.2 m, total 10.2 m; GERS 1298fe0a-a24a-4a49-bf42-55d990b87fe9; Overture footprint area 233 m2, queue height 9.2, floors 3, match score 79.9. Bespoke features in script: porch_front(b,FRONT,0.34,1.7,3.4,4);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,2,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/00000061.py; models/oregon/by-gers/1298fe0a-a24a-4a49-bf42-55d990b87fe9/model.gltf; models/oregon/by-gers/1298fe0a-a24a-4a49-bf42-55d990b87fe9/metadata.json; render1; render2; 00000061-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: half-timber stucco upper storey band added over brick main floor (render was all-brick); entrance portico widened. Script pipeline/manual/00000061.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
