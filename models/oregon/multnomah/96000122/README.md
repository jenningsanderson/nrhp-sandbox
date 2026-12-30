---
nrhp_ref: '96000122'
nrhp_refs_all:
- '96000122'
name: Rose City Electric Automobile Garage
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 124 NW. Twentieth Ave.
gers_id: c5985a9e-9a7c-40cc-9b78-886fcae1543c
status: finished
publishable: true
held_reason: null
lon: -122.69190914444445
lat: 45.52409903333333
eave_height_m: 5.7
total_height_m: 7.35
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000122.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000122.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000122
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/96000122.py
model_file: models/oregon/multnomah/models-by-gers/c5985a9e-9a7c-40cc-9b78-886fcae1543c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69190914444445
  lat: 45.52409903333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000029fc636b47ac5ec03aa869bc19c34640730e9e094dac5ec058c1148a19c346408b225ae14cac5ec04b04aa7f10c34640be03f2db46ac5ec0bca5e6bc10c34640658d7a8846ac5ec0a46318c110c34640b8a2de9d46ac5ec0c62d8b2e14c346407dfd5aa846ac5ec05a71602816c3464011d43abb46ac5ec022669bc019c3464029fc636b47ac5ec03aa869bc19c34640
  bbox:
  - -122.692202
  - 45.523941
  - -122.691805
  - 45.5242234
  index_anchor_offset_m: 7.62
---

# 96000122 — Rose City Electric Automobile Garage

124 NW. Twentieth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c5985a9e-9a7c-40cc-9b78-886fcae1543c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000122.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- O
- p
- e
- n
- i
- n
- g
- s
-  
- m
- o
- d
- e
- l
- l
- e
- d
-  
- i
- n
-  
- h
- i
- s
- t
- o
- r
- i
- c
-  
- (
- p
- r
- e
- -
- i
- n
- f
- i
- l
- l
- )
-  
- f
- o
- r
- m
-  
- p
- e
- r
-  
- n
- o
- m
- i
- n
- a
- t
- i
- o
- n
-  
- r
- e
- h
- a
- b
- i
- l
- i
- t
- a
- t
- i
- o
- n
-  
- i
- n
- t
- e
- n
- t
- ;
-  
- s
- i
- d
- e
- /
- r
- e
- a
- r
-  
- w
- i
- n
- d
- o
- w
- s
-  
- s
- p
- a
- r
- s
- e
-  
- i
- n
-  
- p
- h
- o
- t
- o
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Rose City Electric Automobile Garage (96000122) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `c5985a9e-9a7c-40cc-9b78-886fcae1543c`
- Script: `pipeline/manual/96000122.py`
- Packet: `models/oregon/by-gers/c5985a9e-9a7c-40cc-9b78-886fcae1543c/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000122.pdf cache conflation/oregon/cache/96000122-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000122.pdf cache conflation/oregon/cache/96000122-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/96000122 

### Evidence read/viewed
Sec7+photos: 1910 one-story brick 100x100ft, two 50ft bays; west facade wide auto doorway centre of each bay flanked by two segmental-arch windows/side, stuccoed keystoned lintels, stepped gables over bays, corbelled string course, built-up flat roof.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Openings modelled in historic (pre-infill) form per nomination rehabilitation intent; side/rear windows sparse in photos.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: flat built-up roof rendered as a huge sloped fan; ear-clipped the actual 100x100ft footprint as a flat roof and added corbelled parapet band.
- Iteration: fix applied in `pipeline/manual/96000122.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
