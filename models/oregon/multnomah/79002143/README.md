---
nrhp_ref: '79002143'
nrhp_refs_all:
- '79002143'
name: U.S. Post Office
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 511 NW Broadway
gers_id: 0f298d0a-3476-407f-98ad-73fd34b6ebf3
status: finished
publishable: true
held_reason: null
lon: -122.6780347
lat: 45.5270019
eave_height_m: 22.4
total_height_m: 22.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002143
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
source_script: pipeline/manual/79002143.py
model_file: models/oregon/multnomah/models-by-gers/0f298d0a-3476-407f-98ad-73fd34b6ebf3.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6780347
  lat: 45.5270019
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000003a84e0a760ab5ec0de4c96a47cc346405d047c6d6cab5ec0a306d3307cc3464004bc163e6cab5ec0efc27bb372c346408710fc146cab5ec0cfdc9e7b6ac346406490604f60ab5ec00b2362ef6ac34640e13b7b7860ab5ec02a093f2773c346409975108560ab5ec0dc4b1aa375c346403a84e0a760ab5ec0de4c96a47cc34640
  bbox:
  - -122.6784929
  - 45.5266871
  - -122.6777533
  - 45.5272413
  index_anchor_offset_m: 7.1
---

# 79002143 — U.S. Post Office

511 NW Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `0f298d0a-3476-407f-98ad-73fd34b6ebf3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002143.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- f
- u
- l
- l
-  
- b
- l
- o
- c
- k
- ;
-  
- u
- p
- p
- e
- r
-  
- U
-  
- c
- o
- u
- r
- t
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
- s
- o
- l
- i
- d
-  
- s
- o
- u
- t
- h
-  
- b
- l
- o
- c
- k
- ,
-  
- s
- k
- y
- l
- i
- g
- h
- t
- s
-  
- o
- m
- i
- t
- t
- e
- d
- .
-  
- Q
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
- 1
- 7
- .
- 2
- m
-  
- v
- s
-  
- 6
-  
- s
- t
- o
- r
- e
- y
- s
-  
- m
- o
- d
- e
- l
- l
- e
- d
-  
- 2
- 2
- .
- 4
- m
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**U.S. Post Office (79002143) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `0f298d0a-3476-407f-98ad-73fd34b6ebf3`
- Script: `pipeline/manual/79002143.py`
- Packet: `models/oregon/by-gers/0f298d0a-3476-407f-98ad-73fd34b6ebf3/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002143.pdf cache conflation/oregon/cache/79002143-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002143.pdf cache conflation/oregon/cache/79002143-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/79002143 

### Evidence read/viewed
Sec7+photos: full block rectangular 195ft Broadway/8th x 192ft Glisan/Hoyt, two lower storeys granite base smooth rusticated stone 11 window bays east/west pilasters Doric capitals tall 7x14 semicircular-arch 1st + 5x7 rectangular 2nd steel sash, semicircular entrance arches Ionic engaged columns recessed bronze doors, 3rd banded rustication, three upper smooth masonry, four upper storeys U around north light court extending 86ft east/west, flat roof sawtooth skylights lower.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint full block; upper U court approximated solid south block, skylights omitted. Queue height 17.2m vs 6 storeys modelled 22.4m.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: lower full-block roof missing (hollow base, floating upper slab); ear-clipped lower roof over 195x192ft footprint and capped upper U block.
- Iteration: fix applied in `pipeline/manual/79002143.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
