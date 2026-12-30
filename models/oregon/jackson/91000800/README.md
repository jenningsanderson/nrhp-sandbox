---
nrhp_ref: '91000800'
nrhp_refs_all:
- '91000800'
name: Schuler Apartment Building
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 38 N. Oakdale Ave.
gers_id: 593cd5f8-71df-4d99-b40b-b4530d3a15df
status: finished
publishable: true
held_reason: null
lon: -122.87803133809523
lat: 42.32445233809524
eave_height_m: 11.2
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000800.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000800.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000800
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
source_script: pipeline/manual/91000800.py
model_file: models/oregon/jackson/models-by-gers/593cd5f8-71df-4d99-b40b-b4530d3a15df.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87803133809523
  lat: 42.32445233809524
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000001500000057b08d7832b85ec0361fd7868a2945405d84ce1033b85ec036bd7acb8b2945403f85c88e32b85ec03b7ab2518c294540452bf70233b85ec0be3e29498d294540388b72c435b85ec018aa07718a29454045566ded33b85ec0971f138486294540b099322633b85ec09d386f5287294540ab69cd4532b85ec0a4e77173852945409829520633b85ec06f4a79ad842945402272553431b85ec0e8ba95ca8029454012b4136f2eb85ec0750de9a6832945409bdc39de2eb85ec0fed64e948429454094788a662fb85ec0511d610784294540a66db2fc2fb85ec0d43dfc468529454000d0bc772fb85ec02df98ed085294540e2fb2ce02fb85ec0d309b2af862945405815866d30b85ec0aad2bb1d862945405221681632b85ec025ce8aa889294540c3c5408d31b85ec0d18778358a294540b11298f331b85ec08fda69108b29454057b08d7832b85ec0361fd7868a294540
  bbox:
  - -122.8782817
  - 42.3242429
  - -122.8778341
  - 42.3246242
  index_anchor_offset_m: 2.54
---

# 91000800 — Schuler Apartment Building

38 N. Oakdale Ave., Medford, Jackson County, Oregon.

Status **finished**. GERS `593cd5f8-71df-4d99-b40b-b4530d3a15df`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000800.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- D
- i
- a
- g
- o
- n
- a
- l
-  
- U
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
- a
- c
- c
- e
- p
- t
- e
- d
- ;
-  
- b
- e
- l
- l
-  
- a
- r
- c
- h
- e
- s
-  
- s
- t
- e
- p
- p
- e
- d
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
- i
- o
- n
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Schuler Apartment Building (91000800) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `593cd5f8-71df-4d99-b40b-b4530d3a15df`
- Script: `pipeline/manual/91000800.py`
- Packet: `models/oregon/by-gers/593cd5f8-71df-4d99-b40b-b4530d3a15df/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000800.pdf cache conflation/oregon/cache/91000800-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000800.pdf cache conflation/oregon/cache/91000800-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/91000800 

### Evidence read/viewed
Sec7+photos: Mission stucco 3-story + raised basement (35-40ft), elongated U 135x45ft, courtyard entrance, curvilinear bell-arch parapet gables with tile coping + pent roofs, square hip elevator tower, four 10x10 rear sleeping-porch towers with ribbon windows.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Diagonal U footprint accepted; bell arches stepped approximation.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: Mission bell-arch parapets lacked tile coping at render scale and duplicate crests floated; added tile-coping parapet band (sculpted crests retained).
- Iteration: fix applied in `pipeline/manual/91000800.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
