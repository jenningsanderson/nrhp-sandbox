---
nrhp_ref: '91000050'
nrhp_refs_all:
- '91000050'
name: Schulmerich, Edward, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 614 E. Main St.
gers_id: 4409205f-2a56-4882-b8f9-53b7b26467cd
status: finished
publishable: true
held_reason: null
lon: -122.980412
lat: 45.5222914
eave_height_m: 3.7
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000050.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000050.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000050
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
source_script: pipeline/manual/91000050.py
model_file: models/oregon/washington/models-by-gers/4409205f-2a56-4882-b8f9-53b7b26467cd.gltf
index: models/oregon/washington/index.yaml
---

# 91000050 — Schulmerich, Edward, House

614 E. Main St., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `4409205f-2a56-4882-b8f9-53b7b26467cd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000050.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- i
- n
- c
- l
- u
- d
- e
- s
-  
- p
- o
- r
- c
- h
-  
- z
- o
- n
- e
- ;
-  
- r
- o
- o
- f
-  
- t
- i
- e
- r
- s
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
- o
- v
- e
- r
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
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Schulmerich, Edward, House (91000050) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `4409205f-2a56-4882-b8f9-53b7b26467cd`
- Script: `pipeline/manual/91000050.py`
- Packet: `models/oregon/by-gers/4409205f-2a56-4882-b8f9-53b7b26467cd/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000050.pdf cache conflation/oregon/cache/91000050-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000050.pdf cache conflation/oregon/cache/91000050-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/91000050 

### Evidence read/viewed
Sec7+photos: aeroplane Craftsman bungalow 1.5-story, low multi-tier intersecting gables with overhanging eaves/purlins, L-shaped porch north+west on massive clinker-brick piers, two clinker chimneys, shingle+shiplap, windows in groups of three.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint includes porch zone; roof tiers approximated over footprint.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: L porch lacked its massive clinker-brick piers (slabs floated); added brick piers on north and west porch edges.
- Iteration: fix applied in `pipeline/manual/91000050.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
