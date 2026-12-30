---
nrhp_ref: '96000981'
nrhp_refs_all:
- '96000981'
name: Hotel Western
state: oregon
county: Malheur
county_slug: malheur
city: Nyssa
address: 9 Good Ave.
gers_id: ca4ee472-e640-4258-836e-2d18113ce7ec
status: finished
publishable: true
held_reason: null
lon: -116.99353362
lat: 43.87571426
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000981.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000981.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000981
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
source_script: pipeline/manual/96000981.py
model_file: models/oregon/malheur/models-by-gers/ca4ee472-e640-4258-836e-2d18113ce7ec.gltf
index: models/oregon/malheur/index.yaml
anchor:
  lon: -116.99353362
  lat: 43.87571426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000009cf3f862943f5dc034d18cea19f04540f95f538c983f5dc088cfe7ed19f04540b89ed78e983f5dc043f34aa313f0454090d21165943f5dc0f0f4ef9f13f045409cf3f862943f5dc034d18cea19f04540
  bbox:
  - -116.9936864
  - 43.8755989
  - -116.9934318
  - 43.8757913
  index_anchor_offset_m: 2.94
---

# 96000981 — Hotel Western

9 Good Ave., Nyssa, Malheur County, Oregon.

Status **finished**. GERS `ca4ee472-e640-4258-836e-2d18113ce7ec`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000981.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000981 — Hotel Western, Nyssa**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st Commercial vernacular concrete 1st/brick 2nd,2 bays,glass storefronts transoms,N facade segmental 1/1 sash,parapet sign band photo
Model: eave 7.8 m, total 8.6 m; GERS ca4ee472-e640-4258-836e-2d18113ce7ec; Overture footprint area 438 m2, queue height 6.465176105499268, floors None, match score 55.0. Bespoke features in script: crests(b,FRONT,EAVE,5);band(b,3.9,4.15,'trim',0.09)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/96000981.py; models/oregon/by-gers/ca4ee472-e640-4258-836e-2d18113ce7ec/model.gltf; models/oregon/by-gers/ca4ee472-e640-4258-836e-2d18113ce7ec/metadata.json; render1; render2; 96000981-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: parapet sign band and storefront awning added; upper sash enlarged (render was plain box, N facade features missing). Script pipeline/manual/96000981.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
