---
nrhp_ref: '92001325'
nrhp_refs_all:
- '92001325'
name: Sixes Hotel
state: oregon
county: Curry
county_slug: curry
city: Sixes
address: 93316 Sixes River Rd.
gers_id: d1a739da-af75-49be-88ae-15d928fa9b6d
status: finished
publishable: true
held_reason: null
lon: -124.48034265714286
lat: 42.81775434285714
eave_height_m: 5.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001325
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/92001325.py
model_file: models/oregon/curry/models-by-gers/d1a739da-af75-49be-88ae-15d928fa9b6d.gltf
index: models/oregon/curry/index.yaml
anchor:
  lon: -124.48034265714286
  lat: 42.81775434285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000045f8720bd1e5fc0d8bb3fdeab6845405d482ccebd1e5fc096fac3e0ab684540166bb8c8bd1e5fc00c676d09af684540808ea042bf1e5fc089e4750eaf6845401b6a6f4bbf1e5fc0c1c760c5a9684540585de223bd1e5fc0850bd4bda9684540045f8720bd1e5fc0d8bb3fdeab684540
  bbox:
  - -124.4804257
  - 42.8176801
  - -124.4802934
  - 42.8178423
  index_anchor_offset_m: 5.26
---

# 92001325 — Sixes Hotel

93316 Sixes River Rd., Sixes, Curry County, Oregon.

Status **finished**. GERS `d1a739da-af75-49be-88ae-15d928fa9b6d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001325.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; bay rhythm from nomination photo/text on principal facade, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001325 — Sixes Hotel, Sixes**

Verdict: publishable
Source: NPS nomination Text+Photos PDFs (cache-first, sequential fetch), Section 7 description read and photos viewed
Evidence: 2st balloon-frame tri-gabled ell hotel 26x55ft overall,shiplap under later cladding,S front porch,bunkhouse wing N at right angle in L footprint,photo S+side
Model: eave 5.8 m, total 8.8 m; GERS d1a739da-af75-49be-88ae-15d928fa9b6d; Overture footprint area 156 m2, queue height 5.540471076965332, floors None, match score 64.6. Bespoke script pipeline/manual/92001325.py (footprint-rooted, no generic generator, no photo textures).
Iterations: render1 reviewed against nomination photo/text — largest discrepancies were render azimuth hiding principal facade/portico/tower, roof ridge conflated with tower/cupola total on landmark buildings, and landmark features too small/hidden. Render2 fixes: facade-azimuth render, roof ridge separated from tower/cupola total where applicable, belfry/dome/gallery features raised/enlarged, window height increased on tall civic facades where noted in script.
Held: no
Gaps: unseen elevations inferred plain from footprint; secondary bay rhythm inferred; colours from nomination materials (most photos B&W, paint colour not documented). Separate reviewer follows.
Files: pipeline/manual/92001325.py; models/oregon/by-gers/d1a739da-af75-49be-88ae-15d928fa9b6d/model.gltf; models/oregon/by-gers/d1a739da-af75-49be-88ae-15d928fa9b6d/metadata.json; render1; render2; 92001325-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: S front porch/veranda widened and cross-gable pediment added per S photo/Sec7 (tri-gabled ell). Regenerated bespoke script (no procedural generator), render3 saved: render3.
