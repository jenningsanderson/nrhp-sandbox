---
nrhp_ref: '85003504'
nrhp_refs_all:
- '85003504'
name: Coleman--Scott House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2110 N.E. Sixteenth Ave.
gers_id: 58b1cb2e-5d80-429d-9a92-ae940342fe45
status: finished
publishable: true
held_reason: null
lon: -122.64910213333333
lat: 45.537671833333334
eave_height_m: 7.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003504.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003504.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003504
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
source_script: pipeline/manual/85003504.py
model_file: models/oregon/multnomah/models-by-gers/58b1cb2e-5d80-429d-9a92-ae940342fe45.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64910213333333
  lat: 45.537671833333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000002544543c89a95ec0ed1406c0d3c446402544543c89a95ec069723106d6c446404196aa598ca95ec069723106d6c446404196aa598ca95ec0c305eaded4c44640659a9fd18ca95ec0c305eaded4c44640659a9fd18ca95ec01e49ee55d0c446401717fd578ca95ec01e49ee55d0c446401717fd578ca95ec0e921bf23cfc44640a7052ffa8aa95ec0e921bf23cfc44640a7052ffa8aa95ec03086cd5bd0c44640361fd7868aa95ec03086cd5bd0c44640361fd7868aa95ec05f0432e0d1c44640d2bbc2cc88a95ec05f0432e0d1c44640d2bbc2cc88a95ec0ed1406c0d3c446402544543c89a95ec0ed1406c0d3c44640
  bbox:
  - -122.6492199
  - 45.5375714
  - -122.6489746
  - 45.5377815
  index_anchor_offset_m: 1.34
---

# 85003504 — Coleman--Scott House

2110 N.E. Sixteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `58b1cb2e-5d80-429d-9a92-ae940342fe45`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85003504.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85003504 — Coleman--Scott House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2.5st Colonial frame bevel siding gable black shingles,W principal paired 1/1 windows central pavilion 1st portico boxed/Tuscan columns,Palladian above,2 gabled dormers,photo W/N
Model: eave 7.0 m, total 10.4 m; GERS 58b1cb2e-5d80-429d-9a92-ae940342fe45; Overture footprint area 328 m2, queue height 10.4, floors 3, match score 79.9. Bespoke features in script: columns_front(b,FRONT,4,3.3,1.7,0.34);dormers_front(b,FRONT,2,EAVE,TOTAL);chimneys(b,2,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85003504.py; models/oregon/by-gers/58b1cb2e-5d80-429d-9a92-ae940342fe45/model.gltf; models/oregon/by-gers/58b1cb2e-5d80-429d-9a92-ae940342fe45/metadata.json; render1; render2; 85003504-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: central pavilion pediment added, portico columns taller/wider, roof raised (TOTAL 10.4->11.2). Script pipeline/manual/85003504.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
