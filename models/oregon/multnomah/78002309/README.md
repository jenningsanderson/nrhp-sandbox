---
nrhp_ref: '78002309'
nrhp_refs_all:
- '78002309'
name: Bowles, Joseph R., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1934 SW Vista Ave.
gers_id: 6ab1d897-fdb1-482e-b84d-4b3eea3b2828
status: held
publishable: false
held_reason: HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings
  as one polygon; uniform hip volume fills court
lon: -122.6966498
lat: 45.5130887
eave_height_m: 7.4
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002309.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002309.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002309
quality:
  verdict: held
  held_reason: HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings
    as one polygon; uniform hip volume fills court
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings
    as one polygon; uniform hip volume fills court
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 527m2 about double 4959sqft/2st floorplate
    and includes atrium court/wings as one polygon; uniform hip volume fills court | Verdict: held confirmed.
    Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/78002309.py
model_file: models/oregon/multnomah/models-by-gers/6ab1d897-fdb1-482e-b84d-4b3eea3b2828.gltf
index: models/oregon/multnomah/index.yaml
---

# 78002309 — Bowles, Joseph R., House

1934 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **held** — held: HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings as one polygon; uniform hip volume fills court. GERS `6ab1d897-fdb1-482e-b84d-4b3eea3b2828`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002309.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings as one polygon; uniform hip volume fills court

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings as one polygon; uniform hip volume fills court | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002309 — Bowles, Joseph R., House, Portland**

Verdict: held — HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings as one polygon; uniform hip volume fills court
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st reinforced concrete Spanish tile roof Italian marble columns Sorrento villa,atrium reflecting pool,porte-cochere arcade,photo scale model N+atrium arch
Model: eave 7.4 m, total 10.0 m; GERS 6ab1d897-fdb1-482e-b84d-4b3eea3b2828; Overture footprint area 530 m2, queue height 10.3, floors 3, match score 79.8. Bespoke features in script: columns_front(b,FRONT,5,3.6,2.0,0.6);porch_front(b,FRONT,0.7,2.0,3.4,5)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/78002309.py; models/oregon/by-gers/6ab1d897-fdb1-482e-b84d-4b3eea3b2828/model.gltf; models/oregon/by-gers/6ab1d897-fdb1-482e-b84d-4b3eea3b2828/metadata.json; render1; render2; 78002309-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: held confirmed (atrium court filled by footprint); arcade arched openings and taller marble columns added. Script pipeline/manual/78002309.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
Held reason retained: HELD footprint 527m2 about double 4959sqft/2st floorplate and includes atrium court/wings as one polygon; uniform hip volume fills court
