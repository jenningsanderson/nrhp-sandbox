---
nrhp_ref: '14001076'
nrhp_refs_all:
- '14001076'
name: Rutherford House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 833 NE. Shaver St.
gers_id: cf10312e-be9a-403a-ab34-655c485140a6
status: finished
publishable: true
held_reason: null
lon: -122.65688656
lat: 45.55225576
eave_height_m: 4.1
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001076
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
source_script: pipeline/manual/14001076.py
model_file: models/oregon/multnomah/models-by-gers/cf10312e-be9a-403a-ab34-655c485140a6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65688656
  lat: 45.55225576
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f42cad2b0baa5ec087d80528b2c64640482b082f0baa5ec095229e91adc64640aef94c5109aa5ec04224438eadc646405afbf14d09aa5ec0c9998125b2c64640f42cad2b0baa5ec087d80528b2c64640
  bbox:
  - -122.6569326
  - 45.5521715
  - -122.6568179
  - 45.5523119
  index_anchor_offset_m: 1.78
---

# 14001076 — Rutherford House

833 NE. Shaver St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cf10312e-be9a-403a-ab34-655c485140a6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14001076.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- U
- B
- S
- T
- I
- T
- U
- T
- E
-  
- t
- e
- x
- t
- -
- o
- n
- l
- y
- :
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
- P
- h
- o
- t
- o
- s
-  
- P
- D
- F
-  
- i
- s
-  
- n
- o
- t
- -
- d
- i
- g
- i
- t
- i
- z
- e
- d
-  
- n
- o
- t
- i
- c
- e
- ;
-  
- f
- o
- r
- m
-  
- f
- r
- o
- m
-  
- d
- e
- t
- a
- i
- l
- e
- d
-  
- S
- e
- c
- 7
-  
- o
- n
- l
- y
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Rutherford House (14001076) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `cf10312e-be9a-403a-ab34-655c485140a6`
- Script: `pipeline/manual/14001076.py`
- Packet: `models/oregon/by-gers/cf10312e-be9a-403a-ab34-655c485140a6/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: SUBSTITUTE (labelled in metadata materials/evidence; nomination not digitized)
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001076.pdf cache conflation/oregon/cache/14001076-Text.pdf
- nominationPhotosNotDigitized: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001076.pdf 

### Evidence read/viewed
Sec7 (Photos not digitized): 1.5-story bungalow 24x56ft rectangular, steep hip roof, hip dormers S/E/N, tapered exterior SE chimney + interior chimney, canted bays S+E, central south entry with gabled stoop, frieze, asbestos shingle over beveled siding.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
SUBSTITUTE text-only: nomination Photos PDF is not-digitized notice; form from detailed Sec7 only.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: text-only (photos not digitized): entry stoop posts, south hip dormer emphasis and canted-bay base added per detailed Sec.7.
- Iteration: fix applied in `pipeline/manual/14001076.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
