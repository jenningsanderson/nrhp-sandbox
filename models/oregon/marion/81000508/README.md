---
nrhp_ref: '81000508'
nrhp_refs_all:
- '81000508'
name: Jones-Sherman House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 835 D St., NE
gers_id: c860ff57-ea00-4a26-9244-21f3398d0e29
status: finished
publishable: true
held_reason: null
lon: -123.02723490000001
lat: 44.947156414285715
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000508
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
source_script: pipeline/manual/81000508.py
model_file: models/oregon/marion/models-by-gers/c860ff57-ea00-4a26-9244-21f3398d0e29.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.02723490000001
  lat: 44.947156414285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000c269c18bbec15ec09adf7a5e3b7946401ccf6740bdc15ec0d0b0bdbb3a79464088fb2367bcc15ec08d3ff61f3e794640aa6c0ec6bec15ec05726fc523f79464015aa9b8bbfc15ec0cfaa85483c794640e6b56d73bec15ec076eff2be3b794640c269c18bbec15ec09adf7a5e3b794640
  bbox:
  - -123.027316
  - 44.9471049
  - -123.0271242
  - 44.947245
  index_anchor_offset_m: 2.89
---

# 81000508 — Jones-Sherman House

835 D St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `c860ff57-ea00-4a26-9244-21f3398d0e29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000508.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000508 — Jones-Sherman House, Salem**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2.5st Craftsman bungalow frame gable overhang exposed rafters triangle brackets,gabled projection E facade over porch brick posts,weatherboard/shingle,coupled sash,photo S front
Model: eave 6.6 m, total 10.0 m; GERS c860ff57-ea00-4a26-9244-21f3398d0e29; Overture footprint area 141 m2, queue height 6.2065839767456055, floors None, match score 79.8. Bespoke features in script: porch_front(b,FRONT,0.58,1.9,3.1,4);dormers_front(b,FRONT,1,EAVE,TOTAL);chimneys(b,1,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/81000508.py; models/oregon/by-gers/c860ff57-ea00-4a26-9244-21f3398d0e29/model.gltf; models/oregon/by-gers/c860ff57-ea00-4a26-9244-21f3398d0e29/metadata.json; render1; render2; 81000508-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: gabled facade projection pediment added, porch widened, oversize windows reduced to coupled-sash scale. Script pipeline/manual/81000508.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
