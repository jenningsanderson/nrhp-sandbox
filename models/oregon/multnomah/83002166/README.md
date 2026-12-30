---
nrhp_ref: '83002166'
nrhp_refs_all:
- '83002166'
name: Barnes, Frank C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3533 NE Klickitat
gers_id: a564ac6a-6788-48ed-93c8-43b252db71f2
status: finished
publishable: true
held_reason: null
lon: -122.62753185555555
lat: 45.54702116666667
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002166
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
source_script: pipeline/manual/83002166.py
model_file: models/oregon/multnomah/models-by-gers/a564ac6a-6788-48ed-93c8-43b252db71f2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62753185555555
  lat: 45.54702116666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000d3abb7bc28a85ec06f67ba3203c646403fece0bb28a85ec0394ec06504c646408da6690627a85ec07b0f3c6304c6464004087a0327a85ec0614b34ed07c646406cee43392ca85ec0c6866ef607c64640f58c333c2ca85ec04b8b9f6b04c6464079a235502aa85ec0f88c446804c64640d8c177512aa85ec02ea63e3503c64640d3abb7bc28a85ec06f67ba3203c64640
  bbox:
  - -122.6276999
  - 45.5469726
  - -122.6273812
  - 45.547118
  index_anchor_offset_m: 4.72
---

# 83002166 — Barnes, Frank C., House

3533 NE Klickitat, Portland, Multnomah County, Oregon.

Status **finished**. GERS `a564ac6a-6788-48ed-93c8-43b252db71f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002166.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002166 — Barnes, Frank C., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2.5st Jacobethan stucco parapet gables,S symmetrical facade colossal Composite portico+subordinate portico,3 brick chimneys,2st bay,photo S/W portico
Model: eave 7.4 m, total 11.6 m; GERS a564ac6a-6788-48ed-93c8-43b252db71f2; Overture footprint area 329 m2, queue height 12.4, floors 3, match score 79.7. Bespoke features in script: columns_front(b,FRONT,4,6.8,2.2,0.44);pediment_front(b,FRONT,EAVE,TOTAL,0.46,0.7);chimneys(b,3,TOTAL+0.5);bay_front(b,FRONT,2,EAVE,0.8,2.8)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/83002166.py; models/oregon/by-gers/a564ac6a-6788-48ed-93c8-43b252db71f2/model.gltf; models/oregon/by-gers/a564ac6a-6788-48ed-93c8-43b252db71f2/metadata.json; render1; render2; 83002166-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: colossal portico widened/deepened, parapet-gable pediment added, chimneys raised (render plain long block). Script pipeline/manual/83002166.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
