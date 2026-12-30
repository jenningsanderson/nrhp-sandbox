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
lon: -122.6977259
lat: 45.5095266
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
