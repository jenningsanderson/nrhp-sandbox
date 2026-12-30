---
nrhp_ref: '89001864'
nrhp_refs_all:
- '89001864'
name: Davidson--Childs House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 725 Oak St.
gers_id: 90ee866e-2171-47c0-b22c-a35f31475802
status: finished
publishable: true
held_reason: null
lon: -121.51849240000001
lat: 45.7085876
eave_height_m: 5.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001864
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
source_script: pipeline/manual/89001864.py
model_file: models/oregon/hood_river/models-by-gers/90ee866e-2171-47c0-b22c-a35f31475802.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51849240000001
  lat: 45.7085876
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d0d556ec2f615ec044f7ac6bb4da4640179cc1df2f615ec0bdc3edd0b0da464036035c902d615ec05ebbb4e1b0da4640ef3cf19c2d615ec015731074b4da4640d0d556ec2f615ec044f7ac6bb4da4640
  bbox:
  - -121.51855
  - 45.708521
  - -121.518406
  - 45.708632
  index_anchor_offset_m: 1.62
---

# 89001864 — Davidson--Childs House

725 Oak St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `90ee866e-2171-47c0-b22c-a35f31475802`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001864.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001864 — Davidson--Childs House, Hood River**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1.5st Stick L-plan cross gable clipped dormers,central upper porch over hip front porch chamfered posts brackets circular/clover panels,leaded upper panes,sunburst gables,E sun porch,photo E/N
Model: eave 5.0 m, total 8.8 m; GERS 90ee866e-2171-47c0-b22c-a35f31475802; Overture footprint area 134 m2, queue height 5.3737263679504395, floors None, match score 79.6. Bespoke features in script: porch_front(b,FRONT,0.72,2.0,3.1,5);dormers_front(b,FRONT,2,EAVE,TOTAL);bay_front(b,FRONT,1,EAVE,0.84,2.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/89001864.py; models/oregon/by-gers/90ee866e-2171-47c0-b22c-a35f31475802/model.gltf; models/oregon/by-gers/90ee866e-2171-47c0-b22c-a35f31475802/metadata.json; render1; render2; 89001864-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: 1.5st volume raised (EAVE 5.0->5.8, TOTAL 8.8->9.6), front gable pediment and upper central porch balcony added. Script pipeline/manual/89001864.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
