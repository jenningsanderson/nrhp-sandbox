---
nrhp_ref: '96000171'
nrhp_refs_all:
- '96000171'
name: Dorris, Benjamin Franklin, House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 707 E. 17th Ave.
gers_id: e43d2608-9e1a-409d-9970-6d8519a38d5b
status: finished
publishable: true
held_reason: null
lon: -123.08189815294118
lat: 44.041354000000005
eave_height_m: 6.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000171.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000171.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000171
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
source_script: pipeline/manual/96000171.py
model_file: models/oregon/lane/models-by-gers/e43d2608-9e1a-409d-9970-6d8519a38d5b.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08189815294118
  lat: 44.041354000000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000cf4bc5c63cc55ec0de3422bd4d054640336722113fc55ec0a37895b54d05464009e8740f3fc55ec0023f4fa84c054640a4f1553c3fc55ec06e7f78a74c0546407a72a83a3fc55ec04ac33a9f4b054640ec1681b13ec55ec07442e8a04b054640c297d3af3ec55ec0ce31c5c14a05464015db49e93ec55ec03972eec04a0546402d1d18e53ec55ec05ede776748054640c20d9d433ec55ec0885d25694805464063ee5a423ec55ec046e460db470546401d03b2d73bc55ec01760c4e3470546409a80badc3bc55ec0c82cd6cb4a05464082c8224d3cc55ec09ead28ca4a054640e1e7644e3cc55ec0eb8cef8b4b054640b1edfec23cc55ec0c20d428a4b054640cf4bc5c63cc55ec0de3422bd4d054640
  bbox:
  - -123.0819846
  - 44.0412554
  - -123.0817775
  - 44.0414349
  index_anchor_offset_m: 1.6
---

# 96000171 — Dorris, Benjamin Franklin, House

707 E. 17th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `e43d2608-9e1a-409d-9970-6d8519a38d5b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000171.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000171 — Dorris, Benjamin Franklin, House, Eugene**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Italianate L-plan weatherboard 1st/decorative shingles 2nd,hipped roof 7.5/12 flat metal centre,wrap front porch,tall sash,photo S/N-W
Model: eave 6.8 m, total 9.8 m; GERS e43d2608-9e1a-409d-9970-6d8519a38d5b; Overture footprint area 257 m2, queue height 5.597441673278809, floors None, match score 79.7. Bespoke features in script: porch_front(b,FRONT,0.82,1.9,3.2,6);chimneys(b,1,TOTAL);bay_front(b,FRONT,2,EAVE,0.76,2.6)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/96000171.py; models/oregon/by-gers/e43d2608-9e1a-409d-9970-6d8519a38d5b/model.gltf; models/oregon/by-gers/e43d2608-9e1a-409d-9970-6d8519a38d5b/metadata.json; render1; render2; 96000171-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: wrap porch widened/deepened, hip roof pitch raised TOTAL 9.8->10.8 (7.5/12 pitch per Section 7). Script pipeline/manual/96000171.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
