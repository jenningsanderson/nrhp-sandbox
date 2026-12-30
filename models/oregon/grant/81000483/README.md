---
nrhp_ref: '81000483'
nrhp_refs_all:
- '81000483'
name: Sumpter Valley Railway Passenger Station
state: oregon
county: Grant
county_slug: grant
city: Prairie City
address: Main and Bridge Sts.
gers_id: 42d9da67-6203-48fc-9d53-6fb9cf17d131
status: finished
publishable: true
held_reason: null
lon: -118.70619191111112
lat: 44.45799396666666
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000483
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
source_script: pipeline/manual/81000483.py
model_file: models/oregon/grant/models-by-gers/42d9da67-6203-48fc-9d53-6fb9cf17d131.gltf
index: models/oregon/grant/index.yaml
anchor:
  lon: -118.70619191111112
  lat: 44.45799396666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000a43330f232ad5dc07e9b0f19a03a46403f96992d34ad5dc06d5e3013a03a46409899e32634ad5dc0d906ee409d3a4640ff9e0e1a30ad5dc0a47d62539d3a4640db3b592030ad5dc02b9db415a03a464022b7706a31ad5dc01960d50fa03a4640b776476b31ad5dc05bab8779a03a464039f306f332ad5dc01feffa71a03a4640a43330f232ad5dc07e9b0f19a03a4640
  bbox:
  - -118.7063097
  - 44.457924
  - -118.7060609
  - 44.4580223
  index_anchor_offset_m: 2.93
---

# 81000483 — Sumpter Valley Railway Passenger Station

Main and Bridge Sts., Prairie City, Grant County, Oregon.

Status **finished**. GERS `42d9da67-6203-48fc-9d53-6fb9cf17d131`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000483.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000483 — Sumpter Valley Railway Passenger Station, Prairie City**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st balloon frame cruciform 60x32ft drop siding brownish-red/black trim,jerkin-head cross gables,bracketed wrap canopies E/W wings,3 corbelled chimneys,photo S/E
Model: eave 6.2 m, total 9.4 m; GERS 42d9da67-6203-48fc-9d53-6fb9cf17d131; Overture footprint area 196 m2, queue height 5.152830600738525, floors None, match score 55.0. Bespoke features in script: porch_front(b,FRONT,0.92,1.9,3.2,7);chimneys(b,3,TOTAL)
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were principal-facade visibility at fixed render azimuth, roof pitch/form vs photo, and porch/portico/tower scale. Render2 fixes applied per building in script (see tranche13 fix notes in script comments where changed): steepened/raised landmark roofs and towers, widened porches/porticos, corrected dormer/bay placement, flat-roof ear-clip keeps courtyards open.
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/81000483.py; models/oregon/by-gers/42d9da67-6203-48fc-9d53-6fb9cf17d131/model.gltf; models/oregon/by-gers/42d9da67-6203-48fc-9d53-6fb9cf17d131/metadata.json; render1; render2; 81000483-REVIEW.md

### Independent review (tranche13, separate agent — did not sculpt)
Verdict: publishable confirmed. Section 7 re-read from cache; nomination photo(s) viewed; render2 compared against photo/text.
Largest discrepancy fix: wrap canopy deepened/widened and eave trim band added (render was plain long block, bracketed canopies unreadable). Script pipeline/manual/81000483.py edited, model regenerated, render3 produced.
Iterations: 3. Files: render3; metadata iterations=3, independentReview recorded.
