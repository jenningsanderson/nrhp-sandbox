---
nrhp_ref: '89000518'
nrhp_refs_all:
- '89000518'
name: Shorey, Charles, House
state: oregon
county: Washington
county_slug: washington
city: Hillsboro
address: 905 E. Main St.
gers_id: e0fd52b7-3b90-43c0-a987-9eb376ac4dd3
status: finished
publishable: true
held_reason: null
lon: -122.97531345384616
lat: 45.52249825384615
eave_height_m: 6.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000518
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
source_script: pipeline/manual/89000518.py
model_file: models/oregon/washington/models-by-gers/e0fd52b7-3b90-43c0-a987-9eb376ac4dd3.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.97531345384616
  lat: 45.52249825384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000b2acea9b6abe5ec02eabb019e0c24640ac79e9816abe5ec05666a5a4e2c24640b7ae3d586bbe5ec0f75d6cb5e2c24640db11f3516bbe5ec0564c0059e3c2464069c6a2e96cbe5ec0037cb779e3c24640811f7af76cbe5ec039679f22e2c24640cfd666086cbe5ec06ff02a10e2c246402ef6a8096cbe5ec00382efece1c24640221add416cbe5ec0ec3f21f1e1c24640c944a56c6cbe5ec01256bec2ddc24640ff7744856abe5ec053e9279cddc24640c4a4ae6b6abe5ec046ed7e15e0c24640b2acea9b6abe5ec02eabb019e0c24640
  bbox:
  - -122.9754008
  - 45.522388
  - -122.9752454
  - 45.522567
  index_anchor_offset_m: 0.86
---

# 89000518 — Shorey, Charles, House

905 E. Main St., Hillsboro, Washington County, Oregon.

Status **finished**. GERS `e0fd52b7-3b90-43c0-a987-9eb376ac4dd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000518.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- G
- a
- m
- b
- r
- e
- l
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
- b
- y
-  
- t
- a
- p
- e
- r
- e
- d
-  
- s
- o
- u
- t
- h
-  
- v
- o
- l
- u
- m
- e
-  
- +
-  
- g
- a
- b
- l
- e
-  
- c
- a
- p
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Shorey, Charles, House (89000518) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `e0fd52b7-3b90-43c0-a987-9eb376ac4dd3`
- Script: `pipeline/manual/89000518.py`
- Packet: `models/oregon/by-gers/e0fd52b7-3b90-43c0-a987-9eb376ac4dd3/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000518.pdf cache conflation/oregon/cache/89000518-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000518.pdf cache conflation/oregon/cache/89000518-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/89000518 

### Evidence read/viewed
Sec7+photos: 2-story cross-gabled (stem 20x40, cross 26x13), gambrel-roofed facade volume + steep side/back gables, Eastlake wrap-around porch with spindle brackets, patterned diamond/fishscale shingles above front 2nd windows, shiplap, deep frieze, one remaining corbelled brick chimney.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Gambrel approximated by tapered south volume + gable cap.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: wrap-around Eastlake porch lacked posts and front upper windows were lost; added porch posts and proud front sash (patterned-shingle gable panel retained, labelled in gaps).
- Iteration: fix applied in `pipeline/manual/89000518.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
