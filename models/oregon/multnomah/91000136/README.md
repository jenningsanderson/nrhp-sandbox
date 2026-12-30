---
nrhp_ref: '91000136'
nrhp_refs_all:
- '91000136'
name: Holman, Capt. Herbert, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2359 NW. Overton St.
gers_id: 88fc78d5-3871-4ad3-9cbd-fbb356b5ee5a
status: finished
publishable: true
held_reason: null
lon: -122.6999954
lat: 45.5321383
eave_height_m: 8.8
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000136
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
source_script: pipeline/manual/91000136.py
model_file: models/oregon/multnomah/models-by-gers/88fc78d5-3871-4ad3-9cbd-fbb356b5ee5a.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000136 — Holman, Capt. Herbert, House

2359 NW. Overton St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `88fc78d5-3871-4ad3-9cbd-fbb356b5ee5a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000136.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000136 — Holman, Capt. Herbert, House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 3st Queen Anne/Colonial Revival clapboard ground shingle upper corner pilasters,symmetrical S facade porch,rounded bay,hip/gable roof dormers,photo S/rear
Model: eave 8.8 m, total 12.2 m; GERS 88fc78d5-3871-4ad3-9cbd-fbb356b5ee5a; Overture footprint area 209 m2, queue height 6.1, floors 2, match score 79.6. Bespoke features in script: porch_front(b,FRONT,0.66,2.0,3.4,5);bay_front(b,FRONT,3,EAVE,0.24,2.8);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000136.py; models/oregon/by-gers/88fc78d5-3871-4ad3-9cbd-fbb356b5ee5a/model.gltf; models/oregon/by-gers/88fc78d5-3871-4ad3-9cbd-fbb356b5ee5a/metadata.json; render1; render2; 91000136-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: rounded bay enlarged, porch widened/deepened, roof raised TOTAL 12.2->13.0 for 3st Queen Anne massing. Script pipeline/manual/91000136.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
