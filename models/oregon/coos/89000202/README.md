---
nrhp_ref: '89000202'
nrhp_refs_all:
- '89000202'
name: Tribal Hall of the Confederated Tribes of Coos, Lower Umpqua and Siuslaw Indians
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 338 Wallace St.
gers_id: 6cce6b60-053c-4a49-a46a-2bf8f19a45e9
status: finished
publishable: true
held_reason: null
lon: -124.26588513333334
lat: 43.38874547777778
eave_height_m: 4.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000202.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000202.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000202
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
source_script: pipeline/manual/89000202.py
model_file: models/oregon/coos/models-by-gers/6cce6b60-053c-4a49-a46a-2bf8f19a45e9.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.26588513333334
  lat: 43.38874547777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000b7e809f002115fc0e9d08ec0c4b145406388523104115fc089f02f82c6b14540b54c2b2a07115fc073ee1b04c2b1454033e774b405115fc03fb37ff9bfb14540d32357fb05115fc0d4e81f8ebfb14540ce52b29c04115fc04cdd3aa4bdb145405e3013a001115fc0de5c5727c2b145400427913303115fc0fb83375ac4b14540b7e809f002115fc0e9d08ec0c4b14540
  bbox:
  - -124.2660623
  - 43.3885999
  - -124.2657242
  - 43.3888705
  index_anchor_offset_m: 1.29
---

# 89000202 — Tribal Hall of the Confederated Tribes of Coos, Lower Umpqua and Siuslaw Indians

338 Wallace St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `6cce6b60-053c-4a49-a46a-2bf8f19a45e9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000202.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- e
- x
- t
- e
- n
- s
- i
- o
- n
- s
- ;
-  
- s
- h
- e
- d
-  
- s
- l
- o
- p
- e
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
- s
- l
- a
- b
- s
- ,
-  
- p
- o
- r
- c
- h
-  
- l
- o
- c
- a
- t
- i
- o
- n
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
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Tribal Hall of the Confederated Tribes of Coos, Lower Umpqua and Siuslaw Indians (89000202) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `6cce6b60-053c-4a49-a46a-2bf8f19a45e9`
- Script: `pipeline/manual/89000202.py`
- Packet: `models/oregon/by-gers/6cce6b60-053c-4a49-a46a-2bf8f19a45e9/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000202.pdf cache conflation/oregon/cache/89000202-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000202.pdf cache conflation/oregon/cache/89000202-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/89000202 

### Evidence read/viewed
Sec7+photos: Cape Cod Colonial/English Cottage simplified, steep roof high ridge main meeting volume, gables vertical board-and-batten, roof slope broken full-length eaveless shed extensions symmetrical, cedar shingle walls/roof painted white, three large 16/16 windows end elevations, paired 6/6 elsewhere, front/rear porches under shed continuation, brick chimney.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Diagonal footprint incl extensions; shed slopes approximated slabs, porch locations simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: three large 16/16 end windows rendered white/blank; added proud end-elevation glazing (renovated 67.5x60.5ft plan in Sec.7 matches 406m2 footprint, not oversize).
- Iteration: fix applied in `pipeline/manual/89000202.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
