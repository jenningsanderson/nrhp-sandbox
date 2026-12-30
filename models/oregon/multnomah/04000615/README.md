---
nrhp_ref: '04000615'
nrhp_refs_all:
- '04000615'
name: Sweeney, Straub and Dimm Printing Plant
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 535 NW 16th Ave.
gers_id: 8b486adc-c303-4e4f-91eb-fb5d9ae875b4
status: finished
publishable: true
held_reason: null
lon: -122.68778255
lat: 45.52691898333333
eave_height_m: 8.0
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000615.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000615.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000615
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
source_script: pipeline/manual/04000615.py
model_file: models/oregon/multnomah/models-by-gers/8b486adc-c303-4e4f-91eb-fb5d9ae875b4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68778255
  lat: 45.52691898333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000018456a35ffab5ec0768071ba76c346401d6107840cac5ec0cff9844776c34640293dd34b0cac5ec0e0b1e9526dc34640e5bff68205ac5ec0639005966dc34640489bf408ffab5ec0bcef73d76dc3464018456a35ffab5ec0768071ba76c34640
  bbox:
  - -122.6882639
  - 45.5267738
  - -122.6874411
  - 45.5270608
  index_anchor_offset_m: 5.41
---

# 04000615 — Sweeney, Straub and Dimm Printing Plant

535 NW 16th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8b486adc-c303-4e4f-91eb-fb5d9ae875b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000615.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
-  
- 1
- 9
- 5
- 8
-  
- a
- d
- d
- i
- t
- i
- o
- n
- /
- a
- t
- t
- a
- c
- h
- e
- d
-  
- s
- o
- u
- t
- h
-  
- z
- o
- n
- e
- ;
-  
- s
- t
- e
- e
- l
-  
- s
- a
- s
- h
-  
- l
- i
- g
- h
- t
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
-  
- t
- o
-  
- g
- l
- a
- z
- e
- d
-  
- p
- a
- n
- e
- l
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Sweeney, Straub and Dimm Printing Plant (04000615) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `8b486adc-c303-4e4f-91eb-fb5d9ae875b4`
- Script: `pipeline/manual/04000615.py`
- Packet: `models/oregon/by-gers/8b486adc-c303-4e4f-91eb-fb5d9ae875b4/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000615.pdf cache conflation/oregon/cache/04000615-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000615.pdf cache conflation/oregon/cache/04000615-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/04000615 

### Evidence read/viewed
Sec7+photos: International style painted stucco over concrete, east facade 7 symmetrical bays A:A:B:B:B:A:A large multi-light steel sash upper mirrored shorter lower, flat spandrel panel + parapet, centered recessed entry, north 200ft facade band of 10 steel sash windows, 1958 2-story SW addition sympathetic non-contributing in footprint.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint incl 1958 addition/attached south zone; steel sash lights simplified to glazed panels.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: flat roof fan left the 200x100ft plant hollow on one side; ear-clipped footprint roof and parapet band.
- Iteration: fix applied in `pipeline/manual/04000615.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
