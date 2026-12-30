---
nrhp_ref: '83002144'
nrhp_refs_all:
- '83002144'
name: Storey, George Lincoln, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 910 Pierce St.
gers_id: 59ca8471-313f-4b5f-aeda-1e10410abeee
status: finished
publishable: true
held_reason: null
lon: -122.59347449999999
lat: 45.35336016153846
eave_height_m: 5.9
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002144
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
source_script: pipeline/manual/83002144.py
model_file: models/oregon/clackamas/models-by-gers/59ca8471-313f-4b5f-aeda-1e10410abeee.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.59347449999999
  lat: 45.35336016153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000ea7019dcfba55ec0f9cd0e023cad4640f0164850fca55ec0f957456e3cad4640cc0fb79efca55ec0476b56c73bad46408baa5fe9fca55ec0358a9b093cad4640c0eb3367fda55ec0945055fc3aad464080338c16fba55ec06cf184b938ad464086387b0cfba55ec0cb27d0cc38ad4640f7216fb9faa55ec00d8d278238ad4640277b95c6f9a55ec0e868554b3aad4640cdea7827faa55ec0b23beea53aad4640f11f1cfdf9a55ec0945055fc3aad46408bf5b292fba55ec0cf06aa903cad4640ea7019dcfba55ec0f9cd0e023cad4640
  bbox:
  - -122.5935915
  - 45.353287
  - -122.5933701
  - 45.3534108
  index_anchor_offset_m: 1.5
---

# 83002144 — Storey, George Lincoln, House

910 Pierce St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `59ca8471-313f-4b5f-aeda-1e10410abeee`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002144.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- i
- n
- c
- l
-  
- l
- e
- a
- n
- -
- t
- o
- s
- ;
-  
- l
- o
- g
- g
- i
- a
- /
- p
- o
- r
- t
- i
- c
- o
-  
- p
- l
- a
- c
- e
- d
-  
- o
- n
-  
- N
- W
-  
- f
- r
- o
- n
- t
- ,
-  
- o
- r
- n
- a
- m
- e
- n
- t
-  
- s
- i
- m
- p
- l
- i
- f
- i
- e
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Storey, George Lincoln, House (83002144) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `59ca8471-313f-4b5f-aeda-1e10410abeee`
- Script: `pipeline/manual/83002144.py`
- Packet: `models/oregon/by-gers/59ca8471-313f-4b5f-aeda-1e10410abeee/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002144.pdf cache conflation/oregon/cache/83002144-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002144.pdf cache conflation/oregon/cache/83002144-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/83002144 

### Evidence read/viewed
Sec7+photos: Queen Anne 2-story balloon frame faces west, weatherboard ground/shingle upper flared base, steep offset front gable sheltering 2nd loggia round-arch outer bays, temple-front portico, dentil frieze/pilasters, polygonal north bay + rectilinear south bay, rear lateral gable + lean-tos, corbeled kitchen chimney.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Diagonal footprint incl lean-tos; loggia/portico placed on NW front, ornament simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: temple-front portico/loggia lacked columns and rail; added both on the west front edge.
- Iteration: fix applied in `pipeline/manual/83002144.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
