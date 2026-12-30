---
nrhp_ref: '90000375'
nrhp_refs_all:
- '90000375'
name: Grace Episcopal Church Rectory, Old
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 637 16th St.
gers_id: e21011ad-887b-4478-9276-c648b563d9a8
status: finished
publishable: true
held_reason: null
lon: -123.82582945714286
lat: 46.18671885714286
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000375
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
source_script: pipeline/manual/90000375.py
model_file: models/oregon/clatsop/models-by-gers/e21011ad-887b-4478-9276-c648b563d9a8.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82582945714286
  lat: 46.18671885714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000004e49319bdbf45ec030eeab17e817474090c59162dbf45ec03ec27aede31747400789fe1adaf45ec07fb1080fe4174740373bad36daf45ec00df0ee12e617474091894ad9d8f45ec00d1e0137e6174740eabaa6f6d8f45ec0710b4c5de81747404e49319bdbf45ec030eeab17e8174740
  bbox:
  - -123.8259037
  - 46.1866433
  - -123.8257354
  - 46.1867787
  index_anchor_offset_m: 1.06
---

# 90000375 — Grace Episcopal Church Rectory, Old

637 16th St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `e21011ad-887b-4478-9276-c648b563d9a8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000375.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000375 — Grace Episcopal Church Rectory, Old, Astoria**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st+daylight basement Italianate frame shiplap hipped roof bracketed cornice,E front offset entry+projecting bay,hip porch single Tuscan column,S veranda,2/2 elongated sash,photo NW/SE
Model: eave 7.0 m, total 9.6 m; GERS e21011ad-887b-4478-9276-c648b563d9a8; Overture footprint area 133 m2, queue height 6.193985939025879, floors None, match score 55.0. Bespoke features in script: porch_front(b,FRONT,0.55,1.8,3.2,3);bay_front(b,FRONT,2,EAVE,0.72,2.6);chimneys(b,2,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/90000375.py; models/oregon/by-gers/e21011ad-887b-4478-9276-c648b563d9a8/model.gltf; models/oregon/by-gers/e21011ad-887b-4478-9276-c648b563d9a8/metadata.json; render1; render2; 90000375-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: hip porch widened/deepened and projecting bay enlarged (were token corner features vs E front photo); bracketed cornice band. Script pipeline/manual/90000375.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
