---
nrhp_ref: '92001329'
nrhp_refs_all:
- '92001329'
name: Sparta Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 12 N. Riverside St.
gers_id: 2b064cbc-e9e5-4ea3-ad9e-714341d8ac83
status: finished
publishable: true
held_reason: null
lon: -122.8705324375
lat: 42.3276213125
eave_height_m: 9.6
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001329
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
source_script: pipeline/manual/92001329.py
model_file: models/oregon/jackson/models-by-gers/2b064cbc-e9e5-4ea3-ad9e-714341d8ac83.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.8705324375
  lat: 42.3276213125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000005b785e2ab6b75ec0e010aad4ec2945409efd929eb3b75ec09db98784ef294540b4a61e0eb7b75ec03a37120df7294540b8e4b853bab75ec0d044d8f0f4294540199aa1a7b7b75ec04b091c64ed2945408b27710cb7b75ec04b23c1afec294540791b4064b6b75ec0f21f77b6ec2945405b785e2ab6b75ec0e010aad4ec294540
  bbox:
  - -122.8707475
  - 42.3275356
  - -122.8703381
  - 42.3278519
  index_anchor_offset_m: 9.35
---

# 92001329 — Sparta Building

12 N. Riverside St., Medford, Jackson County, Oregon.

Status **finished**. GERS `2b064cbc-e9e5-4ea3-ad9e-714341d8ac83`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001329.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- C
- u
- r
- v
- e
- d
-  
- c
- o
- r
- n
- e
- r
-  
- a
- p
- p
- r
- o
- x
- i
- m
- a
- t
- e
- d
-  
- w
- i
- t
- h
-  
- a
- n
- g
- l
- e
- d
-  
- e
- n
- t
- r
- y
-  
- v
- o
- l
- u
- m
- e
-  
- o
- n
-  
- f
- o
- o
- t
- p
- r
- i
- n
- t
-  
- c
- o
- r
- n
- e
- r
- ;
-  
- r
- a
- d
- i
- o
-  
- t
- o
- w
- e
- r
- s
-  
- (
- l
- a
- t
- e
- r
- )
-  
- n
- o
- t
-  
- m
- o
- d
- e
- l
- l
- e
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Sparta Building (92001329) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `2b064cbc-e9e5-4ea3-ad9e-714341d8ac83`
- Script: `pipeline/manual/92001329.py`
- Packet: `models/oregon/by-gers/2b064cbc-e9e5-4ea3-ad9e-714341d8ac83/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001329.pdf cache conflation/oregon/cache/92001329-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001329.pdf cache conflation/oregon/cache/92001329-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/92001329 

### Evidence read/viewed
Sec7+photos: 2-story white-glazed brick American Renaissance, flat roof parapet + heavy cornice, curved corner entry recessed with Ionic pilasters/twin columns, storefronts with transom band, regularly spaced upper windows, south 63ft/4 bays, west longer facade.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Curved corner approximated with angled entry volume on footprint corner; radio towers (later) not modelled.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: no roof geometry (hollow white-brick shell in render2); ear-clipped flat roof inside heavy cornice/parapet.
- Iteration: fix applied in `pipeline/manual/92001329.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
