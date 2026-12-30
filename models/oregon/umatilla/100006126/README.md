---
nrhp_ref: '100006126'
nrhp_refs_all:
- '100006126'
name: Rice, Gonzalez M. and Maude R., House
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 503 North Main St.
gers_id: cb9773c7-30f8-4a38-b242-1bf272cbb86f
status: finished
publishable: true
held_reason: null
lon: -118.78957154285715
lat: 45.6768666
eave_height_m: 6.3
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006126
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
source_script: pipeline/manual/100006126.py
model_file: models/oregon/umatilla/models-by-gers/cb9773c7-30f8-4a38-b242-1bf272cbb86f.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78957154285715
  lat: 45.6768666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000000274a95b87b25dc036e3d98aa2d6464067c6ec7687b25dc0e076b2e5a6d64640cb3d6e098ab25dc0c806d2c5a6d64640488d64ea89b25dc066811bcea1d646401ab3db1d88b25dc083f6eae3a1d646403711a22188b25dc03ce8c880a2d646400274a95b87b25dc036e3d98aa2d64640
  bbox:
  - -118.7896751
  - 45.6768129
  - -118.7895116
  - 45.6769683
  index_anchor_offset_m: 4.05
---

# 100006126 — Rice, Gonzalez M. and Maude R., House

503 North Main St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `cb9773c7-30f8-4a38-b242-1bf272cbb86f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100006126.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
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
- T
- e
- x
- t
- /
- P
- h
- o
- t
- o
- s
-  
- r
- e
- t
- u
- r
- n
-  
- P
- N
- G
-  
- p
- l
- a
- c
- e
- h
- o
- l
- d
- e
- r
- ;
-  
- s
- u
- b
- s
- t
- i
- t
- u
- t
- e
-  
- s
- u
- m
- m
- a
- r
- y
- +
- p
- h
- o
- t
- o
-  
- o
- n
- l
- y
- ,
-  
- n
- o
- r
- t
- h
- /
- r
- e
- a
- r
-  
- u
- n
- d
- o
- c
- u
- m
- e
- n
- t
- e
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Rice, Gonzalez M. and Maude R., House (100006126) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `cb9773c7-30f8-4a38-b242-1bf272cbb86f`
- Script: `pipeline/manual/100006126.py`
- Packet: `models/oregon/by-gers/cb9773c7-30f8-4a38-b242-1bf272cbb86f/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: SUBSTITUTE (labelled in metadata materials/evidence; nomination not digitized)
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- substituteSummaryPhoto: https://realestateagentpdx.com/10-new-oregon-homes-and-places-added-to-the-national-historic-registry/20864 
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/100006126 

### Evidence read/viewed
SUBSTITUTE (NPS not digitized): 1915 side-gabled Colonial Revival; c1930 south photo viewed: pedimented south gable with Palladian window, 2.5-story white siding, full south porch with balcony above, east-slope dormers, tall brick chimney, east side porch.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Nomination Text/Photos return PNG placeholder; substitute summary+photo only, north/rear undocumented.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: south porch had only a floating slab/balcony rail in render2; added 6 porch columns, balcony rail with balusters, side-porch posts (substitute c.1930 photo).
- Iteration: fix applied in `pipeline/manual/100006126.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
