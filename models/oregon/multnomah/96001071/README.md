---
nrhp_ref: '96001071'
nrhp_refs_all:
- '96001071'
name: Spokane, Portland and Seattle Railroad Warehouse
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1631 N.W. Thurman St.
gers_id: be1284ea-a77f-493c-941c-78f5b917f820
status: finished
publishable: true
held_reason: null
lon: -122.68826609999999
lat: 45.536046014285716
eave_height_m: 12.6
total_height_m: 12.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001071.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001071.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001071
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
source_script: pipeline/manual/96001071.py
model_file: models/oregon/multnomah/models-by-gers/be1284ea-a77f-493c-941c-78f5b917f820.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68826609999999
  lat: 45.536046014285716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000cbdb114e0bac5ec02b830fcaa0c446406e1c0cd011ac5ec0bfc6e4c3a2c446402d16759c11ac5ec0d853612294c44640f5a8ae3209ac5ec019cd25b094c4464037983c5409ac5ec0b46c52769fc44640361c3b4d0bac5ec0b46c52769fc44640cbdb114e0bac5ec02b830fcaa0c44640
  bbox:
  - -122.6885872
  - 45.5357707
  - -122.6880614
  - 45.5362172
  index_anchor_offset_m: 11.29
---

# 96001071 — Spokane, Portland and Seattle Railroad Warehouse

1631 N.W. Thurman St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `be1284ea-a77f-493c-941c-78f5b917f820`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001071.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- A
- n
- g
- l
- e
- d
-  
- n
- o
- r
- t
- h
-  
- w
- a
- l
- l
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
- ;
-  
- d
- o
- c
- k
-  
- p
- l
- a
- c
- e
- m
- e
- n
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
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Spokane, Portland and Seattle Railroad Warehouse (96001071) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `be1284ea-a77f-493c-941c-78f5b917f820`
- Script: `pipeline/manual/96001071.py`
- Packet: `models/oregon/by-gers/be1284ea-a77f-493c-941c-78f5b917f820/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001071.pdf cache conflation/oregon/cache/96001071-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001071.pdf cache conflation/oregon/cache/96001071-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/96001071 

### Evidence read/viewed
Sec7+photos: 3-story red brick Romanesque warehouse 100x175ft, stepped parapet, rusticated stone base, 5-bay symmetrical south facade with round-arch central portal/sidelights/fanlight + tripartite arched ground windows, paired upper windows with relieving arches, north loading-dock doors, east blind wall.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Angled north wall in footprint; dock placement approximated.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: no roof geometry (open warehouse shell); ear-clipped flat built-up roof and stepped parapet band over 100x175ft footprint.
- Iteration: fix applied in `pipeline/manual/96001071.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
