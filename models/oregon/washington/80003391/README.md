---
nrhp_ref: '80003391'
nrhp_refs_all:
- '80003391'
name: Rice-Gates House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 308 SE Walnut St.
gers_id: 7916793d-6f23-48a3-b385-ee80ee8986b6
status: finished
publishable: true
held_reason: null
lon: -122.9859997
lat: 45.5173636
eave_height_m: 4.7
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003391.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003391.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003391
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
source_script: pipeline/manual/80003391.py
model_file: models/oregon/washington/models-by-gers/7916793d-6f23-48a3-b385-ee80ee8986b6.gltf
index: models/oregon/washington/index.yaml
---

# 80003391 — Rice-Gates House

308 SE Walnut St., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `7916793d-6f23-48a3-b385-ee80ee8986b6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003391.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- P
- o
- r
- c
- h
-  
- b
- a
- s
- e
- s
- /
- b
- a
- l
- u
- s
- t
- r
- a
- d
- e
- s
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
- ;
-  
- m
- a
- n
- s
- a
- r
- d
-  
- t
- a
- p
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
- f
- r
- o
- m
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
- o
- f
- f
- s
- e
- t
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Rice-Gates House (80003391) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `7916793d-6f23-48a3-b385-ee80ee8986b6`
- Script: `pipeline/manual/80003391.py`
- Packet: `models/oregon/by-gers/7916793d-6f23-48a3-b385-ee80ee8986b6/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003391.pdf cache conflation/oregon/cache/80003391-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003391.pdf cache conflation/oregon/cache/80003391-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/80003391 

### Evidence read/viewed
Sec7+photos: 1890 Second Empire L-plan, high brick basement, shiplap, straight mansard encompassing 3/4 of 2nd floor, arched dormers 2N/2W/2E/3S, north+west+south porches, round-arch paired windows, 2 interior brick chimneys, lozenge shingles.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Porch bases/balustrades simplified; mansard taper approximated from footprint offset.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: mansard read as a vertical second-storey box; added sloped mansard planes from eave to inset top on all sides plus north porch posts.
- Iteration: fix applied in `pipeline/manual/80003391.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
