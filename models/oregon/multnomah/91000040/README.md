---
nrhp_ref: '91000040'
nrhp_refs_all:
- '91000040'
name: Del Rey Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2555 NE Glisan St.
gers_id: 564e37de-345a-4b74-b4aa-7aaed4a5b50b
status: finished
publishable: true
held_reason: null
lon: -122.6395654235294
lat: 45.526971435294115
eave_height_m: 7.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000040.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000040.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000040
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
source_script: pipeline/manual/91000040.py
model_file: models/oregon/multnomah/models-by-gers/564e37de-345a-4b74-b4aa-7aaed4a5b50b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6395654235294
  lat: 45.526971435294115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000009f24b8eceba85ec0ee320dd473c34640380884e7efa85ec0ae0a79a97dc346406621f076f3a85ec05c74b2d47ac34640ea6404aff1a85ec08e661b6e76c3464097b1fc54f0a85ec040dd408177c346407f130a11f0a85ec0f9307bd976c34640d86fdc18f1a85ec0a019c40776c3464080e89326efa85ec04ffffe3971c3464092ccea1deea85ec0a816b60b72c34640333a7bc2eda85ec043c70e2a71c34640976945e5f0a85ec0680586ac6ec3464056ae015befa85ec0d56bc4dd6ac346401719d302eaa85ec0504dee1c6fc346409fc893a4eba85ec0018a912573c34640c889c0a2eca85ec0e32e675b72c3464069c6a2e9eca85ec06697b90a73c346409f24b8eceba85ec0ee320dd473c34640
  bbox:
  - -122.6398599
  - 45.5266988
  - -122.6392829
  - 45.5272724
  index_anchor_offset_m: 3.86
---

# 91000040 — Del Rey Apartments

2555 NE Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `564e37de-345a-4b74-b4aa-7aaed4a5b50b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000040.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000040 — Del Rey Apartments, Portland**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st L-plan Spanish Colonial stucco 30 units,clay tile pent roofs,arched openings wrought iron balconies,stepped parapets,photo S Glisan/Hoyt facades
Model: eave 7.0 m, total 8.0 m; GERS 564e37de-345a-4b74-b4aa-7aaed4a5b50b; Overture footprint area 1160 m2, queue height 7.0, floors None, match score 79.5. Bespoke features in script: balconies_front(b,FRONT,2,EAVE,4);crests(b,FRONT,EAVE,6);awning_front(b,FRONT,6.8,0.9,1.1)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/91000040.py; models/oregon/by-gers/564e37de-345a-4b74-b4aa-7aaed4a5b50b/model.gltf; models/oregon/by-gers/564e37de-345a-4b74-b4aa-7aaed4a5b50b/metadata.json; render1; render2; 91000040-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: full tile flat roof corrected to dark built-up roof with deep clay-tile pent awning; stepped parapet crests and arched openings strengthened. Script pipeline/manual/91000040.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
