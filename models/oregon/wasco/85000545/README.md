---
nrhp_ref: '85000545'
nrhp_refs_all:
- '85000545'
name: US Post Office
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 100 W. 2nd St.
gers_id: 0b2edb65-d051-4962-b9fa-272c055df4a4
status: finished
publishable: true
held_reason: null
lon: -121.18464307692308
lat: 45.60229317692308
eave_height_m: 9.2
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000545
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
source_script: pipeline/manual/85000545.py
model_file: models/oregon/wasco/models-by-gers/0b2edb65-d051-4962-b9fa-272c055df4a4.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.18464307692308
  lat: 45.60229317692308
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009cb525bcce4b5ec00c5e4fcf16cd46403e85121ccd4b5ec03a60b24c1acd46401efe9aacd14b5ec097cc0c761ecd4640c3393476d34b5ec034b7e79e1acd4640ac9b4132d34b5ec02e56d4601acd46400be6f91dd44b5ec00553286618cd4640f93889f7d24b5ec0fad8b85917cd464035ad5e8fd34b5ec0d1bb671316cd4640480a1b54d14b5ec0c6ff780a14cd46403c1ae2b3d04b5ec025d4676215cd46407e96427bd04b5ec0ae2d3c2f15cd4640dd5cfc6dcf4b5ec041cd357117cd46409cb525bcce4b5ec00c5e4fcf16cd4640
  bbox:
  - -121.1848216
  - 45.6021741
  - -121.1843939
  - 45.6024921
  index_anchor_offset_m: 5.48
---

# 85000545 — US Post Office

100 W. 2nd St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `0b2edb65-d051-4962-b9fa-272c055df4a4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000545.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000545 — US Post Office, The Dalles**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st+raised basement Classical Revival Tenino sandstone,colossal Corinthian colonnade recessed central bays flat wings,low metal hip roof balustraded parapet,6/6 over 12/12 sash,photo N front
Model: eave 9.2 m, total 11.0 m; GERS 0b2edb65-d051-4962-b9fa-272c055df4a4; Overture footprint area 627 m2, queue height None, floors None, match score 79.8. Bespoke features in script: columns_front(b,FRONT,4,7.6,2.2,0.52);pediment_front(b,FRONT,EAVE,TOTAL,0.58,0.5);band(b,0,1.2,'stone',0.1)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/85000545.py; models/oregon/by-gers/0b2edb65-d051-4962-b9fa-272c055df4a4/model.gltf; models/oregon/by-gers/0b2edb65-d051-4962-b9fa-272c055df4a4/metadata.json; render1; render2; 85000545-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: oversize hip roof replaced by flat roof behind balustraded parapet (low metal hip per Section 7); colonnade enlarged to 6 colossal columns, floating pediment removed. Script pipeline/manual/85000545.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
