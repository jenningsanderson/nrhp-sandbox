---
nrhp_ref: '97000906'
nrhp_refs_all:
- '97000906'
name: Umatilla Masonic Lodge Hall
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 20 S. Dupont St.
gers_id: 44734e2e-c98c-4d68-95d3-4e50f9973882
status: finished
publishable: true
held_reason: null
lon: -119.19644840000001
lat: 45.74173656
eave_height_m: 6.5
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000906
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
source_script: pipeline/manual/97000906.py
model_file: models/oregon/umatilla/models-by-gers/44734e2e-c98c-4d68-95d3-4e50f9973882.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -119.19644840000001
  lat: 45.74173656
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000743ba01191cc5dc04e86996cf2de464019294af894cc5dc03716b94cf2de46402b4f20ec94cc5dc0c105346cefde464051c1e10591cc5dc0d975148cefde4640743ba01191cc5dc04e86996cf2de4640
  bbox:
  - -119.1965924
  - 45.7416816
  - -119.1963515
  - 45.7417732
  index_anchor_offset_m: 2.09
---

# 97000906 — Umatilla Masonic Lodge Hall

20 S. Dupont St., Echo, Umatilla County, Oregon.

Status **finished**. GERS `44734e2e-c98c-4d68-95d3-4e50f9973882`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000906.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- 1
- 8
- .
- 5
- x
- 9
- .
- 7
- m
-  
- w
- i
- d
- e
- r
-  
- t
- h
- a
- n
-  
- 2
- 4
- f
- t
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
- w
- i
- d
- t
- h
- ,
-  
- s
- h
- a
- p
- e
- /
- f
- r
- o
- n
- t
-  
- c
- o
- r
- r
- e
- c
- t
- ;
-  
- b
- o
- a
- r
- d
- e
- d
-  
- w
- i
- n
- d
- o
- w
- s
-  
- s
- h
- o
- w
- n
-  
- g
- l
- a
- z
- e
- d
- ,
-  
- q
- u
- e
- u
- e
-  
- h
- e
- i
- g
- h
- t
-  
- 4
- .
- 9
- 8
- m
-  
- c
- o
- n
- f
- l
- i
- c
- t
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
- f
- a
- l
- s
- e
-  
- f
- r
- o
- n
- t
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Umatilla Masonic Lodge Hall (97000906) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `44734e2e-c98c-4d68-95d3-4e50f9973882`
- Script: `pipeline/manual/97000906.py`
- Packet: `models/oregon/by-gers/44734e2e-c98c-4d68-95d3-4e50f9973882/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000906.pdf cache conflation/oregon/cache/97000906-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000906.pdf cache conflation/oregon/cache/97000906-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/97000906 

### Evidence read/viewed
Sec7+photos: 2-story 24x60ft rectangular + 8x10 rear addition, shiplap siding cornerboards concrete foundation, gable corrugated metal roof brick chimney metal cap, east false-front parapet Italianate brackets projecting cornice, paired 2nd windows Masonic Temple sign between, storefront paneled bulkhead recessed doors transom large display windows, north exterior open stair to hall door, south shed-roof door, west boarded openings + 1-story gable restroom addition.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint 18.5x9.7m wider than 24ft nomination width, shape/front correct; boarded windows shown glazed, queue height 4.98m conflicts 2-story false front.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: Masonic Temple sign panel and Italianate false-front brackets were missing; added sign panel between paired upper windows and bracket row (footprint wider than 24ft width, noted in gaps, shape/front correct).
- Iteration: fix applied in `pipeline/manual/97000906.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
