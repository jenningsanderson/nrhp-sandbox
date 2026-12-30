---
nrhp_ref: '82001513'
nrhp_refs_all:
- '82001513'
name: Spalding Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 319 SW Washington St.
gers_id: d88e9535-d309-4da0-b104-df44c24b0d1e
status: finished
publishable: true
held_reason: null
lon: -122.6750950125
lat: 45.5198432875
eave_height_m: 47.3
total_height_m: 47.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001513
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
source_script: pipeline/manual/82001513.py
model_file: models/oregon/multnomah/models-by-gers/d88e9535-d309-4da0-b104-df44c24b0d1e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6750950125
  lat: 45.5198432875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000008000000dad6602b32ab5ec0fd74f2d885c2464035fa87e32fab5ec076ba3d528ec24640329d8ce035ab5ec015a6947c91c24640f6679a0b37ab5ec0be1017258dc24640d779652838ab5ec09c60490389c246400141ca9937ab5ec04906cab788c24640c15a102535ab5ec00eac996b87c24640dad6602b32ab5ec0fd74f2d885c24640
  bbox:
  - -122.6753026
  - 45.5197097
  - -122.6747979
  - 45.5200649
  index_anchor_offset_m: 3.98
---

# 82001513 — Spalding Building

319 SW Washington St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d88e9535-d309-4da0-b104-df44c24b0d1e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001513.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- U
-  
- l
- i
- g
- h
- t
-  
- c
- o
- u
- r
- t
-  
- n
- o
- r
- t
- h
-  
- n
- o
- t
-  
- i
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
- p
- o
- l
- y
- g
- o
- n
- ;
-  
- g
- r
- o
- u
- n
- d
-  
- r
- e
- m
- o
- d
- e
- l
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
-  
- t
- o
-  
- h
- i
- s
- t
- o
- r
- i
- c
-  
- b
- a
- s
- e
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Spalding Building (82001513) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `d88e9535-d309-4da0-b104-df44c24b0d1e`
- Script: `pipeline/manual/82001513.py`
- Packet: `models/oregon/by-gers/d88e9535-d309-4da0-b104-df44c24b0d1e/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001513.pdf cache conflation/oregon/cache/82001513-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001513.pdf cache conflation/oregon/cache/82001513-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/82001513 

### Evidence read/viewed
Sec7+photos: reads 12 stories, 100x100ft U-plan, 7-bay facades, Doric limestone first floor ~25ft with tall windows, limestone 2nd, buff brick shaft 8 floors, terra-cotta capital top 2 with pilasters, crowning entablature with antefixes, balustrade parapet, fire escapes outer bays.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
U light court north not in footprint polygon; ground remodel simplified to historic base.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: crowning entablature/balustrade parapet and roof were fan-open; ear-clipped roof and added crowning band.
- Iteration: fix applied in `pipeline/manual/82001513.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
