---
nrhp_ref: '96001048'
nrhp_refs_all:
- '96001048'
name: Stange, August J., House
state: oregon
county: Union
county_slug: union
city: La Grande
address: 1612 Walnut St.
gers_id: 46695797-63aa-4529-9c2b-c26d8cf551ab
status: finished
publishable: true
held_reason: null
lon: -118.10478087777778
lat: 45.32643598888889
eave_height_m: 6.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001048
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
source_script: pipeline/manual/96001048.py
model_file: models/oregon/union/models-by-gers/46695797-63aa-4529-9c2b-c26d8cf551ab.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -118.10478087777778
  lat: 45.32643598888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000003ebe73deb5865dc075a7e095c9a94640bb3b7ce3b5865dc0ddb243fcc3a946406901da56b3865dc0f5f411f8c3a94640b6e33c52b3865dc099219fa1c9a94640451152b7b3865dc099219fa1c9a94640e6f10fb6b3865dc07a7885f4caa94640f756c96cb5865dc039b709f7caa9464056760b6eb5865dc0e0e70995c9a946403ebe73deb5865dc075a7e095c9a94640
  bbox:
  - -118.1048516
  - 45.326293
  - -118.1046949
  - 45.3265065
  index_anchor_offset_m: 6.34
---

# 96001048 — Stange, August J., House

1612 Walnut St., La Grande, Union County, Oregon.

Status **finished**. GERS `46695797-63aa-4529-9c2b-c26d8cf551ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001048.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- i
- n
- c
- l
- u
- d
- e
- s
-  
- s
- u
- n
- r
- o
- o
- m
- /
- p
- o
- r
- t
- e
- -
- c
- o
- c
- h
- e
- r
- e
-  
- z
- o
- n
- e
- ;
-  
- b
- o
- w
- e
- d
-  
- p
- o
- r
- t
- i
- c
- o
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
- t
- r
- a
- i
- g
- h
- t
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Stange, August J., House (96001048) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `46695797-63aa-4529-9c2b-c26d8cf551ab`
- Script: `pipeline/manual/96001048.py`
- Packet: `models/oregon/by-gers/46695797-63aa-4529-9c2b-c26d8cf551ab/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001048.pdf cache conflation/oregon/cache/96001048-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001048.pdf cache conflation/oregon/cache/96001048-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/96001048 

### Evidence read/viewed
Sec7+photos: Colonial Revival 2-story side-gabled 37x59ft axis N-S, pedimented gable ends with roundels, east bowed Doric portico with pedimented bay/deck above, west rectangular porte-cochere coupled Doric columns flanked by two tall outside brick chimneys, arched dormers east, north 2-story sunroom step-down roof.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint includes sunroom/porte-cochere zone; bowed portico approximated straight.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: east bowed Doric portico / porte-cochere deck floated without columns or rail; added portico columns and deck rail.
- Iteration: fix applied in `pipeline/manual/96001048.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
