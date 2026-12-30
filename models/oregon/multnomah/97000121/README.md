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
lon: -122.6542581909091
lat: 45.539195860606064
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
anchor:
  lon: -122.6542581909091
  lat: 45.539195860606064
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000021000000a5b09ccedfa95ec051bea08504c5464005d0decfdfa95ec01572a59e05c546407c0679e2dea95ec0d3b029a105c54640cf04d4e5dea95ec08a68853309c54640c88047afe1a95ec00deb7c2e09c546409e019aade1a95ec01424b6bb07c54640fe7f9c30e1a95ec0a9e38cbc07c5464069c0c52fe1a95ec04494e5da06c546401591bccee1a95ec01a1538d906c54640575238cce1a95ec0ec26423404c54640e66be058e1a95ec081e6183504c5464051ac0958e1a95ec06fc3de7a03c54640e6de0db3e1a95ec0db03087a03c54640bc5f60b1e1a95ec00b32b89c01c54640c9586dfedfa95ec05e3013a001c5464093b8d8fedfa95ec09471e71d02c546401d88765fdfa95ec0bdf0941f02c5464088c89f5edfa95ec0f3c1d77c01c5464077f0b84ddda95ec0dc7f098101c546404150244edda95ec0b88f81e101c546408400cfacdba95ec00b8edce401c54640e31f11aedba95ec0756ca92803c54640bfea6dd8dba95ec0756ca92803c546407e29f2dadba95ec01572a59e05c5464000338408dda95ec05633219c05c54640a1134207dda95ec08d7a2d8d04c54640edd8637ddea95ec0397cd28904c546402379f87cdea95ec00a6eff2504c54640dbaff14fdfa95ec0e0ee512404c5464046f01a4fdfa95ec0406d54a703c5464040ff9831e0a95ec016eea6a503c54640d5be6f32e0a95ec0bcfec98404c54640a5b09ccedfa95ec051bea08504c54640
  bbox:
  - -122.6544072
  - 45.5391079
  - -122.6540329
  - 45.5393433
  index_anchor_offset_m: 7.26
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
