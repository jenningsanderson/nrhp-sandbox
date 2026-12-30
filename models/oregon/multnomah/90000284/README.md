---
nrhp_ref: '90000284'
nrhp_refs_all:
- '90000284'
name: Gangware, Roy and Leola, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4848 SW. Humphrey Blvd.
gers_id: 9fc33d07-91a0-42b2-9039-93a95ea87dcd
status: finished
publishable: true
held_reason: null
lon: -122.72641191304346
lat: 45.504561960869566
eave_height_m: 6.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000284.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000284.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000284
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
source_script: pipeline/manual/90000284.py
model_file: models/oregon/multnomah/models-by-gers/9fc33d07-91a0-42b2-9039-93a95ea87dcd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.72641191304346
  lat: 45.504561960869566
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000017000000010638737eae5ec017d522a298c04640a702ee797eae5ec0ff30f8ea99c04640d03648d27fae5ec0edf318e599c04640c5fe57c27fae5ec0aea0698995c046404e16ad927eae5ec0d11a289595c046402497ff907eae5ec037cc2b3295c04640e36256397eae5ec08aca863595c046405ac466367eae5ec0079046aa94c04640374d44647dae5ec0d80baab294c046405bb0f95d7dae5ec0f0afd46993c046406170cd1d7dae5ec0afee586c93c0464079b29b197dae5ec08cf09b6791c0464031a715f07cae5ec045fc1e5091c04640a80826ed7cae5ec0f1457bbc90c04640910e0f617cae5ec003835ac290c046404f4d93637cae5ec0e5c5d33c91c046409d0480747bae5ec04b010e4691c04640b57460947bae5ec0acc20bc798c046400e8c17667cae5ec0dc46a8be98c04640972a07697cae5ec023c55b4299c04640662d05a47dae5ec06a8bc63599c04640dd8e15a17dae5ec0e75086aa98c04640010638737eae5ec017d522a298c04640
  bbox:
  - -122.7265516
  - 45.504417
  - -122.7262851
  - 45.5046972
  index_anchor_offset_m: 2.35
---

# 90000284 — Gangware, Roy and Leola, House

4848 SW. Humphrey Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9fc33d07-91a0-42b2-9039-93a95ea87dcd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000284.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000284 — Gangware, Roy and Leola, House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2.5st English Tudor thin red Roman brick half-timber entries,multiple gable roof dormers all elevations,double-gabled front portico,bowed bays N/S,fluted chimneys,photo S/W
Model: eave 6.8 m, total 10.8 m; GERS 9fc33d07-91a0-42b2-9039-93a95ea87dcd; Overture footprint area 392 m2, queue height 7.4, floors 2, match score 79.9. Bespoke features in script: porch_front(b,FRONT,0.36,1.8,3.4,4);dormers_front(b,FRONT,3,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.74,3.0);chimneys(b,2,TOTAL+0.5)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/90000284.py; models/oregon/by-gers/9fc33d07-91a0-42b2-9039-93a95ea87dcd/model.gltf; models/oregon/by-gers/9fc33d07-91a0-42b2-9039-93a95ea87dcd/metadata.json; render1; render2; 90000284-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: main roof corrected gable->steep hip with intersecting gables (Section 7), TOTAL 10.8->11.6, fluted chimneys taller. Script pipeline/manual/90000284.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
