---
nrhp_ref: 07001378
nrhp_refs_all:
- 07001378
name: Kern, Grace, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1740 SW West Point Ct.
gers_id: 8fe75429-862d-476a-abe4-f09a07c6cf02
status: finished
publishable: true
held_reason: null
lon: -122.6969004
lat: 45.5165218
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001378.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001378.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001378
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
source_script: pipeline/manual/07001378.py
model_file: models/oregon/multnomah/models-by-gers/8fe75429-862d-476a-abe4-f09a07c6cf02.gltf
index: models/oregon/multnomah/index.yaml
---

# 07001378 — Kern, Grace, House

1740 SW West Point Ct., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8fe75429-862d-476a-abe4-f09a07c6cf02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001378.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07001378 — Kern, Grace, House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st+2st basement Georgian/Colonial Revival red brick slate roof concave S facade symmetrical,leaded casements,2 end chimneys,photo S front
Model: eave 6.8 m, total 10.2 m; GERS 8fe75429-862d-476a-abe4-f09a07c6cf02; Overture footprint area 230 m2, queue height 7.2, floors 2, match score 79.9. Bespoke features in script: chimneys(b,2,TOTAL+0.4);pediment_front(b,FRONT,EAVE,TOTAL,0.3,0.35)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/07001378.py; models/oregon/by-gers/8fe75429-862d-476a-abe4-f09a07c6cf02/model.gltf; models/oregon/by-gers/8fe75429-862d-476a-abe4-f09a07c6cf02/metadata.json; render1; render2; 07001378-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: end chimneys raised to photo scale, central entry porch added, leaded casements enlarged on concave S facade. Script pipeline/manual/07001378.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
