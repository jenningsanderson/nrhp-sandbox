---
nrhp_ref: '89000102'
nrhp_refs_all:
- '89000102'
name: Troy Laundry Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1025 SE Pine
gers_id: 6916bfe9-e684-4a9a-946c-ad90d8d3a221
status: finished
publishable: true
held_reason: null
lon: -122.65507964000001
lat: 45.5210254
eave_height_m: 8.6
total_height_m: 10.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000102.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000102.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000102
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
source_script: pipeline/manual/89000102.py
model_file: models/oregon/multnomah/models-by-gers/6916bfe9-e684-4a9a-946c-ad90d8d3a221.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65507964000001
  lat: 45.5210254
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a1c096b2e7a95ec033e8df89b4c246402abeeb7df4a95ec03e20d099b4c246403bfbca83f4a95ec002dfc897abc246407e5de1b8e7a95ec0f6a6d887abc24640a1c096b2e7a95ec033e8df89b4c24640
  bbox:
  - -122.655549
  - 45.5208597
  - -122.6547667
  - 45.5211365
  index_anchor_offset_m: 6.81
---

# 89000102 — Troy Laundry Building

1025 SE Pine, Portland, Multnomah County, Oregon.

Status **finished**. GERS `6916bfe9-e684-4a9a-946c-ad90d8d3a221`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000102.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- F
- o
- o
- t
- p
- r
- i
- n
- t
-  
- r
- e
- c
- t
- a
- n
- g
- l
- e
-  
- m
- e
- r
- g
- e
- s
-  
- o
- r
- i
- g
- i
- n
- a
- l
-  
- +
-  
- n
- o
- r
- t
- h
-  
- a
- d
- d
- i
- t
- i
- o
- n
- s
- ;
-  
- d
- i
- f
- f
- e
- r
- e
- n
- t
- i
- a
- t
- e
- d
-  
- 1
- -
- s
- t
- o
- r
- y
-  
- n
- o
- r
- t
- h
-  
- v
- s
-  
- 2
- -
- s
- t
- o
- r
- y
-  
- s
- o
- u
- t
- h
-  
- b
- l
- o
- c
- k
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Troy Laundry Building (89000102) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `6916bfe9-e684-4a9a-946c-ad90d8d3a221`
- Script: `pipeline/manual/89000102.py`
- Packet: `models/oregon/by-gers/6916bfe9-e684-4a9a-946c-ad90d8d3a221/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000102.pdf cache conflation/oregon/cache/89000102-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000102.pdf cache conflation/oregon/cache/89000102-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/89000102 

### Evidence read/viewed
Sec7+photos: 2-story red common-bond brick Colonial Revival industrial, flat roof full parapet cast-concrete cap, stepped parapets east/west + smaller south corners cast concrete/brick panels, south 7 bays recessed between brick pilasters triangle/diamond ornaments, paired/triple 2/2+transom 1st 4/4 2nd cast sills/lintels, relief brick frieze below cornice, 1-story concrete north additions 1953-54 parking/office/loading.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint rectangle merges original + north additions; differentiated 1-story north vs 2-story south block.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: no roofs at all (hollow rectangle merging original + north additions); added differentiated flat roofs: 2-storey south block and 1-storey north additions, parapet cap band.
- Iteration: fix applied in `pipeline/manual/89000102.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
