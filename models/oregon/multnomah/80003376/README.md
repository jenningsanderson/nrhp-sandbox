---
nrhp_ref: '80003376'
nrhp_refs_all:
- '80003376'
name: Trevett-Nunn House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2347 NW Flanders St.
gers_id: e07c79e5-8b7d-46fe-a9a0-7da5b117f779
status: finished
publishable: true
held_reason: null
lon: -122.69950312857142
lat: 45.525731885714286
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003376.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003376.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003376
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
source_script: pipeline/manual/80003376.py
model_file: models/oregon/multnomah/models-by-gers/e07c79e5-8b7d-46fe-a9a0-7da5b117f779.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69950312857142
  lat: 45.525731885714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000e8fb04abc5ac5ec0348ddc8948c34640fbce8a03c3ac5ec0cf7fb4a448c346402b81391fc3ac5ec0eac836154ec346404ef5bfb7c4ac5ec0de9046054ec34640b319f1aec4ac5ec056b3733f4cc346407dd2e4bdc5ac5ec0c7f88b344cc34640e8fb04abc5ac5ec0348ddc8948c34640
  bbox:
  - -122.6995692
  - 45.5256512
  - -122.6994027
  - 45.5258204
  index_anchor_offset_m: 2.89
---

# 80003376 — Trevett-Nunn House

2347 NW Flanders St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e07c79e5-8b7d-46fe-a9a0-7da5b117f779`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003376.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- l
- a
- n
- t
-  
- b
- a
- y
-  
- f
- a
- c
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
- r
- e
- c
- t
- i
- l
- i
- n
- e
- a
- r
-  
- p
- r
- o
- j
- e
- c
- t
- i
- o
- n
- s
- ;
-  
- l
- a
- t
- t
- i
- c
- e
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
- r
- a
- i
- l
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Trevett-Nunn House (80003376) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `e07c79e5-8b7d-46fe-a9a0-7da5b117f779`
- Script: `pipeline/manual/80003376.py`
- Packet: `models/oregon/by-gers/e07c79e5-8b7d-46fe-a9a0-7da5b117f779/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003376.pdf cache conflation/oregon/cache/80003376-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003376.pdf cache conflation/oregon/cache/80003376-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/80003376 

### Evidence read/viewed
Sec7+photos: symmetrical south facade central entry flanked slant bays extending to roof both stories, full-width porch 3 steps + balcony on four sets paired 6x6 posts lattice, architrave/frieze/dentil cornice continuous, truncated hip roof pedimented dormers front/north/east cedar shingle, large west attic-studio gabled dormer balustrade oval windows flanking brick chimney, shutters 2nd front.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Slant bay faces approximated rectilinear projections; lattice/balustrade simplified rails.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: full-width porch + balcony lacked its four sets of paired posts and balustrade; added paired posts and balcony rail on the south front.
- Iteration: fix applied in `pipeline/manual/80003376.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
