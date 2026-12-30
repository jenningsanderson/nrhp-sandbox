---
nrhp_ref: '01001066'
nrhp_refs_all:
- '01001066'
name: Moore, John and Mary, House
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: 320 Kirk Ave.
gers_id: cb088c48-49ba-490e-9dac-ead683aeb762
status: finished
publishable: true
held_reason: null
lon: -122.98139667999999
lat: 44.3924165
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001066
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
source_script: pipeline/manual/01001066.py
model_file: models/oregon/linn/models-by-gers/cb088c48-49ba-490e-9dac-ead683aeb762.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.98139667999999
  lat: 44.3924165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ee7c9aeed0be5ec0648401953b32464006bf68ead0be5ec03c253152393246401465259cccbe5ec0dd1cf86239324640fd2257a0ccbe5ec0057cc8a53b324640ee7c9aeed0be5ec0648401953b324640
  bbox:
  - -122.9815022
  - 44.3923743
  - -122.9812384
  - 44.3924453
  index_anchor_offset_m: 2.23
---

# 01001066 — Moore, John and Mary, House

320 Kirk Ave., Brownsville, Linn County, Oregon.

Status **finished**. GERS `cb088c48-49ba-490e-9dac-ead683aeb762`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01001066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01001066 — Moore, John and Mary, House, Brownsville**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st long low vernacular/Queen Anne wood house front-facing gable with prominent 1st cutaway bay,porch,snow photo front/side elevations
Model: eave 3.6 m, total 6.2 m; GERS cb088c48-49ba-490e-9dac-ead683aeb762; Overture footprint area 160 m2, queue height 4.3767008781433105, floors None, match score 79.9. Bespoke features in script: porch_front(b,FRONT,0.55,1.7,2.8,4);bay_front(b,FRONT,1,EAVE,0.78,2.2);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/01001066.py; models/oregon/by-gers/cb088c48-49ba-490e-9dac-ead683aeb762/model.gltf; models/oregon/by-gers/cb088c48-49ba-490e-9dac-ead683aeb762/metadata.json; render1; render2; 01001066-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: front-facing main gable added and TOTAL 6.2->7.6 so 1.5st main block reads over long rear wing (was uniform low slab). Script pipeline/manual/01001066.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
