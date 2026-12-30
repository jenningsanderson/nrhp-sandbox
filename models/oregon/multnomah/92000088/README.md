---
nrhp_ref: '92000088'
nrhp_refs_all:
- '92000088'
name: Autzen, Thomas J., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2425 NE. Alameda
gers_id: 48306f94-50a2-4b82-a76a-ca69392a9f8a
status: finished
publishable: true
held_reason: null
lon: -122.64031726
lat: 45.55155152
eave_height_m: 7.2
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000088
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
source_script: pipeline/manual/92000088.py
model_file: models/oregon/multnomah/models-by-gers/48306f94-50a2-4b82-a76a-ca69392a9f8a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64031726
  lat: 45.55155152
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a00000081f7448df8a85ec0755b22179cc64640b5d32016fba85ec0fd38f5dc9dc64640498dbfa3fca85ec0462575029ac64640ba4269b9fda85ec094c2bcc799c64640675eb301fda85ec0ea20af0793c646406eb191dafaa85ec02667727b93c646403ece3461fba85ec0e2ef726c98c6464056b77a4efaa85ec0b1c1c2499ac6464009c1aa7af9a85ec0403a2b5899c6464081f7448df8a85ec0755b22179cc64640
  bbox:
  - -122.6404861
  - 45.551362
  - -122.6401704
  - 45.5516926
  index_anchor_offset_m: 6.84
---

# 92000088 — Autzen, Thomas J., House

2425 NE. Alameda, Portland, Multnomah County, Oregon.

Status **finished**. GERS `48306f94-50a2-4b82-a76a-ca69392a9f8a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000088.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000088 — Autzen, Thomas J., House, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Tudor brick+half-timber multi-gabled cement tile roof,angled bays leaded casements S/E,hipped dormers,2 brick chimneys,irregular angled plan,photo SE/S gable
Model: eave 7.2 m, total 11.4 m; GERS 48306f94-50a2-4b82-a76a-ca69392a9f8a; Overture footprint area 413 m2, queue height 11.2, floors 2, match score 79.8. Bespoke features in script: dormers_front(b,FRONT,3,EAVE,TOTAL);bay_front(b,FRONT,2,EAVE,0.78,3.2);chimneys(b,2,TOTAL+0.4)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/92000088.py; models/oregon/by-gers/48306f94-50a2-4b82-a76a-ca69392a9f8a/model.gltf; models/oregon/by-gers/48306f94-50a2-4b82-a76a-ca69392a9f8a/metadata.json; render1; render2; 92000088-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: roof corrected gable sail->hip, TOTAL 11.4->9.7 (render roof towered over house); half-timber upper band added. Script pipeline/manual/92000088.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
