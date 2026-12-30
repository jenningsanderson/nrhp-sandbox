---
nrhp_ref: '90000294'
nrhp_refs_all:
- '90000294'
name: Trinity Place Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 117 NW. Trinity Pl.
gers_id: 36c7f93c-5b3c-419d-b50c-5f50d4c41313
status: finished
publishable: true
held_reason: null
lon: -122.6917036
lat: 45.5239655
eave_height_m: 14.0
total_height_m: 15.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000294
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
source_script: pipeline/manual/90000294.py
model_file: models/oregon/multnomah/models-by-gers/36c7f93c-5b3c-419d-b50c-5f50d4c41313.gltf
index: models/oregon/multnomah/index.yaml
---

# 90000294 — Trinity Place Apartments

117 NW. Trinity Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `36c7f93c-5b3c-419d-b50c-5f50d4c41313`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000294.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- t
- r
- a
- c
- e
- s
-  
- w
- i
- n
- g
- s
- /
- c
- o
- u
- r
- t
- ;
-  
- b
- a
- y
- s
- /
- b
- a
- l
- c
- o
- n
- i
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
- ,
-  
- l
- o
- g
- o
- /
- f
- i
- r
- e
-  
- e
- s
- c
- a
- p
- e
-  
- o
- m
- i
- t
- t
- e
- d
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Trinity Place Apartments (90000294) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `36c7f93c-5b3c-419d-b50c-5f50d4c41313`
- Script: `pipeline/manual/90000294.py`
- Packet: `models/oregon/by-gers/36c7f93c-5b3c-419d-b50c-5f50d4c41313/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000294.pdf cache conflation/oregon/cache/90000294-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000294.pdf cache conflation/oregon/cache/90000294-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/90000294 

### Evidence read/viewed
Sec7+photos: 4-story red Flemish-bond brick ~150x100ft tripartite massing two projecting wings recessed entrance court, twin entrances at wing junctures Tudor-arch arcades, stone quoins/lintels/sills/belt+sill courses warm white, proliferation projecting 2-story bay windows + wood balconies, flat roof stepped geometric parapets stone coping, Knighton logo medallions, brick chimney stacks.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint traces wings/court; bays/balconies approximated, logo/fire escape omitted.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: flat roof missing over wings (hollow U in render2); ear-clipped footprint roof preserving entrance court, stepped parapet band added.
- Iteration: fix applied in `pipeline/manual/90000294.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
