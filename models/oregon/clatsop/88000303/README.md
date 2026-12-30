---
nrhp_ref: '88000303'
nrhp_refs_all:
- '88000303'
name: Noonan--Norblad House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1625 Grand Ave.
gers_id: 9ee02aa3-bc59-4be3-b519-f1cb1d632e56
status: finished
publishable: true
held_reason: null
lon: -123.82506324
lat: 46.18595724
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000303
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
source_script: pipeline/manual/88000303.py
model_file: models/oregon/clatsop/models-by-gers/9ee02aa3-bc59-4be3-b519-f1cb1d632e56.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82506324
  lat: 46.18595724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000de1a7d71cef45ec05c8dec4acb1747405c14877dccf45ec056e4219dcb174740e53cadecccf45ec02add02aed017474031a30ee1cef45ec09bc6f65ad0174740de1a7d71cef45ec05c8dec4acb174740
  bbox:
  - -123.8251269
  - 46.1858915
  - -123.8249811
  - 46.1860559
  index_anchor_offset_m: 1.94
---

# 88000303 — Noonan--Norblad House

1625 Grand Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `9ee02aa3-bc59-4be3-b519-f1cb1d632e56`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000303.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000303 — Noonan--Norblad House, Astoria**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st+basement/attic Dutch Colonial 28x53ft gambrel cross boxed eaves,bevel siding,N formal facade Tuscan portico/porch enclosed glazing,photo N/E
Model: eave 6.4 m, total 10.2 m; GERS 9ee02aa3-bc59-4be3-b519-f1cb1d632e56; Overture footprint area 160 m2, queue height 6.175484657287598, floors None, match score 79.9. Bespoke features in script: porch_front(b,FRONT,0.52,1.8,3.3,4);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/88000303.py; models/oregon/by-gers/9ee02aa3-bc59-4be3-b519-f1cb1d632e56/model.gltf; models/oregon/by-gers/9ee02aa3-bc59-4be3-b519-f1cb1d632e56/metadata.json; render1; render2; 88000303-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: gambrel front gable pediment added (was plain hip), porch widened/deepened. Script pipeline/manual/88000303.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
