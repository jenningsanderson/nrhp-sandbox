---
nrhp_ref: '97000121'
nrhp_refs_all:
- '97000121'
name: Thompson Court Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2304--2314 NE 11th Ave.
gers_id: e6b9990b-85f3-427c-8334-3722875e48e3
status: finished
publishable: true
held_reason: null
lon: -122.654346
lat: 45.5392176
eave_height_m: 7.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000121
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
source_script: pipeline/manual/97000121.py
model_file: models/oregon/multnomah/models-by-gers/e6b9990b-85f3-427c-8334-3722875e48e3.gltf
index: models/oregon/multnomah/index.yaml
---

# 97000121 — Thompson Court Apartments

2304--2314 NE 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e6b9990b-85f3-427c-8334-3722875e48e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000121 — Thompson Court Apartments, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st L-plan Modernistic dark red brick,mission stepped curvilinear parapets central pavilions blind lunettes,red tile shed pent roofs,arched portal,irregular fenestration,photo street/court
Model: eave 7.0 m, total 8.2 m; GERS e6b9990b-85f3-427c-8334-3722875e48e3; Overture footprint area 463 m2, queue height 7.6, floors 2, match score 79.9. Bespoke features in script: crests(b,FRONT,EAVE,3);awning_front(b,FRONT,6.9,0.95,1.3);pediment_front(b,FRONT,EAVE,EAVE+1.5,0.3,0.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/97000121.py; models/oregon/by-gers/e6b9990b-85f3-427c-8334-3722875e48e3/model.gltf; models/oregon/by-gers/e6b9990b-85f3-427c-8334-3722875e48e3/metadata.json; render1; render2; 97000121-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: clay-tile pent roof colour/depth and stepped parapet crests strengthened (render flat dark roof, mission detail lost). Script pipeline/manual/97000121.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
