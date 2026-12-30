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
lon: -122.6969014325
lat: 45.5165626125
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
anchor:
  lon: -122.6969014325
  lat: 45.5165626125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000028000000758cd0749bac5ec0d2544fe61fc24640ec32fca79bac5ec06023a4c920c24640456458c59bac5ec0cc63cdc820c246400ad6dde19bac5ec0c630ccae20c246406f6d3c339cac5ec066fa809b20c24640c2b0b26c9cac5ec0ef53556820c2464009a52f849cac5ec05b947e6720c246404babc6b79cac5ec04f2e7c3320c246405d47663f9cac5ec091990b5c1ec24640f2ef332e9cac5ec0c750a96d1ec2464027d87f9d9bac5ec0e0e0664c1cc24640b11a4b589bac5ec0eb4669801cc246401c1659219bac5ec0928bd6f61bc24640e0cf95ad9aac5ec0c870862c1cc2464040ad58b299ac5ec0c26b97361cc246407c0dc17199ac5ec00f37f11f1cc24640ff4a9d3699ac5ec0814ef7f01bc24640828879fb98ac5ec0ce1951da1bc24640170335c698ac5ec010adbab31bc24640dced1fb097ac5ec0614381881ec24640dc0429c297ac5ec06d7b71981ec246403b0d62b197ac5ec05062c6ca1ec24640411251a797ac5ec0a9c1340c1fc24640d6d127a897ac5ec0f6e8b23d1fc24640596b28b597ac5ec04f48217f1fc246407d2a02f797ac5ec09698c2de1fc246400b13fc2598ac5ec00d11dced1fc2464070c1638998ac5ec02553aae91fc246408e4d3cb198ac5ec07f28e2be1fc246409a9c35d398ac5ec0c08d39741fc24640d053d3e498ac5ec00882b68b1fc24640d5100b6b99ac5ec073243c461ec24640d527147d99ac5ec050d88f5e1ec2464052bc259499ac5ec0bb18b95d1ec2464052d32ea699ac5ec0020d36751ec246408d47043e9aac5ec0858f2d701ec24640bd55d7a19aac5ec09065c1c41fc246404c27c8be9aac5ec01ff296ab1fc24640ab8b25f69aac5ec0e4ed523420c24640758cd0749bac5ec0d2544fe61fc24640
  bbox:
  - -122.6970653
  - 45.5164704
  - -122.6967562
  - 45.5166256
  index_anchor_offset_m: 4.51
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
