---
nrhp_ref: '90001514'
nrhp_refs_all:
- '90001514'
name: Hickey, James, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6719 SE 29th Ave.
gers_id: e3037bc6-5d36-4b07-a8f9-5a38fae119fd
status: finished
publishable: true
held_reason: null
lon: -122.6337184
lat: 45.47430017777778
eave_height_m: 6.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001514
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
source_script: pipeline/manual/90001514.py
model_file: models/oregon/multnomah/models-by-gers/e3037bc6-5d36-4b07-a8f9-5a38fae119fd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6337184
  lat: 45.47430017777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000f808ebb58fa85ec09e2e41fcb2bc464058b89b968ea85ec075af93fab2bc4640c3f8c4958ea85ec09899e326b4bc4640ac5d6e8b8da85ec0d95a5f24b4bc4640c39f3c878da85ec04241295ab9bc4640fe55911b8fa85ec00080ad5cb9bc46409315681c8fa85ec0b977c36cb8bc4640104bb9b18fa85ec0e3f6706eb8bc4640f808ebb58fa85ec09e2e41fcb2bc4640
  bbox:
  - -122.6337714
  - 45.474212
  - -122.6336382
  - 45.4744068
  index_anchor_offset_m: 1.77
---

# 90001514 — Hickey, James, House

6719 SE 29th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e3037bc6-5d36-4b07-a8f9-5a38fae119fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001514.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001514 — Hickey, James, House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Tudor rectangle+side wings brick 1st half-timber 2nd,clipped gables large front gable+entry gable,off-centre decorative brick chimney,leaded glass,photo E front/side
Model: eave 6.8 m, total 10.6 m; GERS e3037bc6-5d36-4b07-a8f9-5a38fae119fd; Overture footprint area 195 m2, queue height 9.9, floors 2, match score 79.6. Bespoke features in script: porch_front(b,FRONT,0.34,1.6,3.3,3);chimneys(b,1,TOTAL+0.5);dormers_front(b,FRONT,2,EAVE,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/90001514.py; models/oregon/by-gers/e3037bc6-5d36-4b07-a8f9-5a38fae119fd/model.gltf; models/oregon/by-gers/e3037bc6-5d36-4b07-a8f9-5a38fae119fd/metadata.json; render1; render2; 90001514-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: half-timber upper band over brick ground floor, front gable pediment, decorative chimney raised (render all-brick plain block). Script pipeline/manual/90001514.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
