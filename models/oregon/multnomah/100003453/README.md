---
nrhp_ref: '100003453'
nrhp_refs_all:
- '100003453'
name: Sigglin, Charles O., Flats
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 701-709 SE 16th Ave.
gers_id: a73f8ca6-b57c-4f71-ad3c-95ab3ec85ffb
status: finished
publishable: true
held_reason: null
lon: -122.64983428000001
lat: 45.51775036
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003453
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
source_script: pipeline/manual/100003453.py
model_file: models/oregon/multnomah/models-by-gers/a73f8ca6-b57c-4f71-ad3c-95ab3ec85ffb.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64983428000001
  lat: 45.51775036
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000048090b3895a95ec0a2dfade243c246407288b83995a95ec005ad1b4a48c2464088179f5d99a95ec070ed444948c24640c3d32b6599a95ec04ee152df43c2464048090b3895a95ec0a2dfade243c24640
  bbox:
  - -122.6499875
  - 45.5176963
  - -122.6497326
  - 45.5178311
  index_anchor_offset_m: 2.48
---

# 100003453 — Sigglin, Charles O., Flats

701-709 SE 16th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a73f8ca6-b57c-4f71-ad3c-95ab3ec85ffb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100003453.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- e
- a
- s
- t
-  
- p
- r
- i
- m
- a
- r
- y
-  
- f
- a
- c
- a
- d
- e
-  
- f
- r
- o
- m
-  
- S
- e
- c
- 7
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Sigglin, Charles O., Flats (100003453) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `a73f8ca6-b57c-4f71-ad3c-95ab3ec85ffb`
- Script: `pipeline/manual/100003453.py`
- Packet: `models/oregon/by-gers/a73f8ca6-b57c-4f71-ad3c-95ab3ec85ffb/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: SUBSTITUTE (labelled in metadata materials/evidence; nomination not digitized)
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003453.pdf cache conflation/oregon/cache/100003453-Text.pdf
- nominationPhotosNotDigitized: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003453.pdf 

### Evidence read/viewed
Sec7 (Photos not digitized): 2.5-story fourplex Craftsman/Shingle/Colonial, hip roof with double front-facing shingle gables, lap siding, deep front porch + second-story balcony, east shallow bay windows with 3 sash each, decorative groupings under gables.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
SUBSTITUTE text-only: Photos PDF PNG placeholder; east primary facade from Sec7.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: text-only (photos not digitized): deep front porch + second-storey balcony had no columns/rail; added both per Sec.7.
- Iteration: fix applied in `pipeline/manual/100003453.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
