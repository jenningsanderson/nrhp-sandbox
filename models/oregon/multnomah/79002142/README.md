---
nrhp_ref: '79002142'
nrhp_refs_all:
- '79002142'
- '79002136'
name: Multnomah County Courthouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1021 SW 4th Ave.
gers_id: 64ecdd7f-fb33-4882-afe2-18559454939e
status: finished
publishable: true
held_reason: null
lon: -122.67820595
lat: 45.51634765
eave_height_m: 30.0
total_height_m: 32.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002142.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002142.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002142
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills
    light court/grounds; oversize merged polygon
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: held — HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2)
    courthouse and fills light court/grounds; oversize merged polygon | Verdict: held confirmed. Section
    7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.'
sculpt: sculpt.py
source_script: pipeline/manual/79002142.py
model_file: models/oregon/multnomah/models-by-gers/64ecdd7f-fb33-4882-afe2-18559454939e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67820595
  lat: 45.51634765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000452c62d861ab5ec0b6bddd921cc246400fd7c5c86dab5ec09b9141ee22c2464066b15e5672ab5ec06873412212c246406666666666ab5ec0839fddc60bc246406886432564ab5ec07f390e1714c24640452c62d861ab5ec0b6bddd921cc24640
  bbox:
  - -122.6788536
  - 45.5159844
  - -122.677847
  - 45.516691
  index_anchor_offset_m: 10.23
---

# 79002142 — Multnomah County Courthouse

1021 SW 4th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `64ecdd7f-fb33-4882-afe2-18559454939e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002142.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: held — HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon | Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002142 — U.S. Courthouse, Portland**

Verdict: held — HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 8st+basement/attic 160ft square doughnut 65x78ft light court,Wilkerson sandstone,N Main facade 11 bays rusticated base 24 granite steps,photo N entry
Model: eave 30.0 m, total 32.0 m; GERS 64ecdd7f-fb33-4882-afe2-18559454939e; Overture footprint area 3709 m2, queue height 22.91482925415039, floors 6, match score 55.0. Bespoke features in script: columns_front(b,FRONT,6,6.5,2.4,0.55);band(b,6.4,7.0,'trim',0.12);band(b,25.5,26.2,'trim',0.12)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/79002142.py; models/oregon/by-gers/64ecdd7f-fb33-4882-afe2-18559454939e/model.gltf; models/oregon/by-gers/64ecdd7f-fb33-4882-afe2-18559454939e/metadata.json; render1; render2; 79002142-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: held confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: held confirmed (3685m2 fills light court/grounds); windows enlarged, entry columns taller, rusticated base band. Script pipeline/manual/79002142.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
Held reason retained: HELD footprint 3685m2/79x78m exceeds 160ft-square (2378m2) courthouse and fills light court/grounds; oversize merged polygon
