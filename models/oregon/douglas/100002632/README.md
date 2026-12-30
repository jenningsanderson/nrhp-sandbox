---
nrhp_ref: '100002632'
nrhp_refs_all:
- '100002632'
name: Mooers, Dr. Robert R. and Mary Helen, House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 1247 SE Kane St.
gers_id: 7c205005-c671-4fee-bb26-601b19ef3af2
status: finished
publishable: true
held_reason: null
lon: -123.3450606
lat: 43.2014514
eave_height_m: 4.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002632.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002632.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002632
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
source_script: pipeline/manual/100002632.py
model_file: models/oregon/douglas/models-by-gers/7c205005-c671-4fee-bb26-601b19ef3af2.gltf
index: models/oregon/douglas/index.yaml
---

# 100002632 — Mooers, Dr. Robert R. and Mary Helen, House

1247 SE Kane St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `7c205005-c671-4fee-bb26-601b19ef3af2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100002632.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100002632 — Mooers, Dr. Robert R. and Mary Helen, House, Roseburg**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 1st Contemporary Ranch side-gable vertical board (blue-grey embedded photo) sandstone chimney/screen wall,deep full-width S patio 5 posts broad gable,W recessed entry screens,embedded nomination photos
Model: eave 4.0 m, total 6.4 m; GERS 7c205005-c671-4fee-bb26-601b19ef3af2; Overture footprint area 430 m2, queue height 4.093829154968262, floors None, match score 79.7. Bespoke features in script: porch_front(b,FRONT,0.88,3.2,3.3,5);chimneys(b,1,TOTAL+0.8);band(b,0,1.0,'stone',0.08)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/100002632.py; models/oregon/by-gers/7c205005-c671-4fee-bb26-601b19ef3af2/model.gltf; models/oregon/by-gers/7c205005-c671-4fee-bb26-601b19ef3af2/metadata.json; render1; render2; 100002632-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: full-width patio expressed: stone screen-wall base band, taller sandstone chimney, larger patio glazing (render solid slab). Script pipeline/manual/100002632.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
