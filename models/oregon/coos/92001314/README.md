---
nrhp_ref: '92001314'
nrhp_refs_all:
- '92001314'
name: Sherwood, A. J., House
state: oregon
county: Coos
county_slug: coos
city: Coquille
address: 257 E. Main St.
gers_id: fabab77a-be78-4738-b570-4cb1dfa03d36
status: finished
publishable: true
held_reason: null
lon: -124.18630571111112
lat: 43.173519533333334
eave_height_m: 7.2
total_height_m: 13.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001314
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
source_script: pipeline/manual/92001314.py
model_file: models/oregon/coos/models-by-gers/fabab77a-be78-4738-b570-4cb1dfa03d36.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.18630571111112
  lat: 43.173519533333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e1e533eaeb0b5fc0aecca50238964540c2dabd81ee0b5fc06c393c2938964540864c439eee0b5fc050bc6f213496454075bc13fdeb0b5fc0924fd9fa33964540c39e76f8eb0b5fc06ebb75a334964540bdf84784eb0b5fc0c7bebf9c34964540823cbb7ceb0b5fc08b72c4b535964540ec1d24faeb0b5fc0c72e51bd35964540e1e533eaeb0b5fc0aecca50238964540
  bbox:
  - -124.1864391
  - 43.1734613
  - -124.186248
  - 43.1735889
  index_anchor_offset_m: 5.21
---

# 92001314 — Sherwood, A. J., House

257 E. Main St., Coquille, Coos County, Oregon.

Status **finished**. GERS `fabab77a-be78-4738-b570-4cb1dfa03d36`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001314.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- T
- o
- w
- e
- r
-  
- c
- o
- r
- n
- e
- r
-  
- p
- l
- a
- c
- e
- d
-  
- f
- r
- o
- m
-  
- p
- h
- o
- t
- o
- s
-  
- r
- e
- l
- a
- t
- i
- v
- e
-  
- t
- o
-  
- f
- a
- c
- a
- d
- e
- ;
-  
- s
- p
- i
- n
- d
- l
- e
- w
- o
- r
- k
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

**Sherwood, A. J., House (92001314) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `fabab77a-be78-4738-b570-4cb1dfa03d36`
- Script: `pipeline/manual/92001314.py`
- Packet: `models/oregon/by-gers/fabab77a-be78-4738-b570-4cb1dfa03d36/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001314.pdf cache conflation/oregon/cache/92001314-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001314.pdf cache conflation/oregon/cache/92001314-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/92001314 

### Evidence read/viewed
Sec7+photos: Queen Anne 2.5-story shiplap, hip roof with multiple gables, large 3-story corner tower with conical cap, encircling facade porch with turned posts/balustrade, polygonal bays and oriels, three corbelled brick chimneys, dentil window heads.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Tower corner placed from photos relative to facade; spindlework simplified.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: encircling facade porch had slabs only; added turned-post columns and balustrade rail on both porch edges.
- Iteration: fix applied in `pipeline/manual/92001314.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
