---
nrhp_ref: '91000058'
nrhp_refs_all:
- '91000058'
name: New Houston Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 230 NW Sixth Ave.
gers_id: bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7
status: finished
publishable: true
held_reason: null
lon: -122.67618997142857
lat: 45.524992857142855
eave_height_m: 15.8
total_height_m: 16.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000058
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
source_script: pipeline/manual/91000058.py
model_file: models/oregon/multnomah/models-by-gers/bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67618997142857
  lat: 45.524992857142855
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000045c4831c4aab5ec090cd9f8037c34640da5548f949ab5ec0e84b6f7f2ec3464006b6eff645ab5ec06bfc789e2ec34640fb6fca8143ab5ec03673edb02ec34640dd280d9043ab5ec0992cee3f32c3464066de05a543ab5ec072b4f4b237c3464045c4831c4aab5ec090cd9f8037c34640
  bbox:
  - -122.6763984
  - 45.5248565
  - -122.6759953
  - 45.5251373
  index_anchor_offset_m: 6.47
---

# 91000058 — New Houston Hotel

230 NW Sixth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000058.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000058 — New Houston Hotel, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 4st U-plan unreinforced brick Commercial white brick pilasters 6 bays W/5 N,storefront steel columns,entablature herringbone panels,flat built-up roof,photo W/N corner
Model: eave 15.8 m, total 16.6 m; GERS bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7; Overture footprint area 941 m2, queue height 15.8, floors 4, match score 55.0. Bespoke features in script: crests(b,FRONT,EAVE,6);band(b,3.6,3.9,'trim',0.1);band(b,12.4,12.7,'trim',0.1)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000058.py; models/oregon/by-gers/bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7/model.gltf; models/oregon/by-gers/bb829fbe-b9b4-423f-8d09-c7bba5f5b6d7/metadata.json; render1; render2; 91000058-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: classroom-scale windows enlarged/densified and fire-escape balconies added (render windows were pinholes vs W/N photo). Script pipeline/manual/91000058.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
