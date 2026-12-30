---
nrhp_ref: '87000328'
nrhp_refs_all:
- '87000328'
name: Town Club, The
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2115 S.W. Salmon St.
gers_id: be50734e-e307-4e7d-b6fe-4145ddb62c0d
status: finished
publishable: true
held_reason: null
lon: -122.69459328666667
lat: 45.52112974
eave_height_m: 9.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000328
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
source_script: pipeline/manual/87000328.py
model_file: models/oregon/multnomah/models-by-gers/be50734e-e307-4e7d-b6fe-4145ddb62c0d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69459328666667
  lat: 45.52112974
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000f0000000a68226c78ac5ec0880c50bfb0c24640074a65e572ac5ec0ef810cd3adc2464096f0df1772ac5ec0b7befedab0c2464013b3035372ac5ec03a6f08fab0c246405b96afcb70ac5ec0614c9fc2b6c246409c3d867d71ac5ec0559ee51eb7c246403d66fbeb70ac5ec08f0c8343b9c24640e31126d673ac5ec029cb10c7bac246405f75898f74ac5ec09ca6cf0eb8c24640adb6ac0c74ac5ec08408ddcab7c246405911da1775ac5ec0577c43e1b3c24640d6bcf44075ac5ec074f112f7b3c2464076f9d68775ac5ec0bc75feedb2c24640c376418e77ac5ec01beec8fdb3c246400a68226c78ac5ec0880c50bfb0c24640
  bbox:
  - -122.69485
  - 45.5209297
  - -122.6943845
  - 45.521325
  index_anchor_offset_m: 7.0
---

# 87000328 — Town Club, The

2115 S.W. Salmon St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `be50734e-e307-4e7d-b6fe-4145ddb62c0d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000328.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- p
- l
- i
- t
-  
- l
- e
- v
- e
- l
- s
- /
- t
- e
- r
- r
- a
- c
- e
-  
- l
- e
- v
- e
- l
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
- U
-  
- n
- o
- t
- c
- h
-  
- k
- e
- p
- t
- ,
-  
- d
- e
- t
- a
- c
- h
- e
- d
-  
- g
- a
- r
- a
- g
- e
-  
- n
- o
- t
-  
- m
- o
- d
- e
- l
- l
- e
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Town Club, The (87000328) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `be50734e-e307-4e7d-b6fe-4145ddb62c0d`
- Script: `pipeline/manual/87000328.py`
- Packet: `models/oregon/by-gers/be50734e-e307-4e7d-b6fe-4145ddb62c0d/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000328.pdf cache conflation/oregon/cache/87000328-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000328.pdf cache conflation/oregon/cache/87000328-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/87000328 

### Evidence read/viewed
Sec7+photos: 1931 Mediterranean 3-story split-level brick U-shaped arms enclosing west terrace, Salmon facade 87ft east elevation ~120ft, low hipped red clay tile roof copper gutters, paired 4-pane casements ground with raised rounded blind arches fan brick tympanum, shuttered upper windows plain heads stretcher course, diamond-pattern brick frieze, garden terrace.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Split levels/terrace levels simplified; footprint U notch kept, detached garage not modelled.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: hipped tile roof slabs overshot the U arms by metres in render2; shrank all three hip volumes to their arms (direct edit) and added diamond-frieze band.
- Iteration: fix applied in `pipeline/manual/87000328.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
