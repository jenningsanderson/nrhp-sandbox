---
nrhp_ref: '82003748'
nrhp_refs_all:
- '82003748'
name: Empire Block
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 21--37 SW Emigrant Ave.
gers_id: 3019f276-21d9-4598-bbb2-0926a83f4959
status: finished
publishable: true
held_reason: null
lon: -118.7869604375
lat: 45.67061805
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003748.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003748.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003748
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
source_script: pipeline/manual/82003748.py
model_file: models/oregon/umatilla/models-by-gers/3019f276-21d9-4598-bbb2-0926a83f4959.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.7869604375
  lat: 45.67061805
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000004a8d1a5db25dc0eafc25f3d9d5464015a529a762b25dc03fabcc94d6d54640ece698e260b25dc060c2b2e3d0d546409ce9149a5ab25dc01cdb21b4d4d5464042e32e675bb25dc0aad15048d7d54640b325ab225cb25dc0980a3bd6d6d546404e8bb0975cb25dc00e4f0a4ed8d54640004a8d1a5db25dc0eafc25f3d9d54640
  bbox:
  - -118.7872713
  - 45.6704373
  - -118.7867799
  - 45.6707138
  index_anchor_offset_m: 6.42
---

# 82003748 — Empire Block

21--37 SW Emigrant Ave., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `3019f276-21d9-4598-bbb2-0926a83f4959`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003748.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003748 — Empire Block, Pendleton**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Italianate brick 70x100ft,4 shop bays S Emigrant+stair bay,2nd pilaster strips paired sash segmental arches blind arcade parapet,photo S/W aerial
Model: eave 8.2 m, total 9.0 m; GERS 3019f276-21d9-4598-bbb2-0926a83f4959; Overture footprint area 643 m2, queue height None, floors None, match score 79.8. Bespoke features in script: awning_front(b,FRONT,3.6,0.92,1.4);crests(b,FRONT,EAVE,7);band(b,4.1,4.35,'trim',0.1)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/82003748.py; models/oregon/by-gers/3019f276-21d9-4598-bbb2-0926a83f4959/model.gltf; models/oregon/by-gers/3019f276-21d9-4598-bbb2-0926a83f4959/metadata.json; render1; render2; 82003748-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: shop-bay spacing widened to 20ft bays, parapet cornice band added, storefront awning deepened. Script pipeline/manual/82003748.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
