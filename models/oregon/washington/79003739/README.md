---
nrhp_ref: '79003739'
nrhp_refs_all:
- '79003739'
name: Tigard, John W., House
state: oregon
county: Washington
county_slug: washington
city: Tigard
address: 10310 SW Canterbury Lane
gers_id: 07f576fa-0699-4f07-9cd9-1a9c0230afd2
status: finished
publishable: true
held_reason: null
lon: -122.78324291999999
lat: 45.41442608
eave_height_m: 3.7
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003739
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
source_script: pipeline/manual/79003739.py
model_file: models/oregon/washington/models-by-gers/07f576fa-0699-4f07-9cd9-1a9c0230afd2.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.78324291999999
  lat: 45.41442608
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c60556c41fb25ec0d7b7dd150bb5464031467fc31fb25ec0887082250db54640362b91fa21b25ec047af06280db54640954ad3fb21b25ec095f661180bb54640c60556c41fb25ec0d7b7dd150bb54640
  bbox:
  - -122.7833242
  - 45.4144008
  - -122.7831887
  - 45.414464
  index_anchor_offset_m: 1.26
---

# 79003739 — Tigard, John W., House

10310 SW Canterbury Lane, Tigard, Washington County, Oregon.

Status **finished**. GERS `07f576fa-0699-4f07-9cd9-1a9c0230afd2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003739.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- 7
- 4
- m
- 2
-  
- s
- m
- a
- l
- l
- e
- r
-  
- t
- h
- a
- n
-  
- 2
- 5
- x
- 4
- 1
- f
- t
-  
- p
- l
- a
- n
- ,
-  
- l
- e
- a
- n
- -
- t
- o
- /
- b
- a
- y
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
- a
- t
-  
- e
- d
- g
- e
- s
- .

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**Tigard, John W., House (79003739) — tranche 8 sculptor review**

- Status: **publishable**
- GERS: `07f576fa-0699-4f07-9cd9-1a9c0230afd2`
- Script: `pipeline/manual/79003739.py`
- Packet: `models/oregon/by-gers/07f576fa-0699-4f07-9cd9-1a9c0230afd2/model.gltf` + `metadata.json`
- Renders: render1, render2
- Source: NRHP nomination Text (Section 7 read) + Photos (viewed), cache-first in conflation/oregon/cache
- Method: bespoke manual sculpt from description + pictures; Overture footprint/GERS roots/orients and sizes the model; NRHP nomination is canonical for form/materials; no generic generator, no photo textures. Separate reviewer to follow (not this sculptor pass).

### Materials
- nominationText: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003739.pdf cache conflation/oregon/cache/79003739-Text.pdf
- nominationPhotos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003739.pdf cache conflation/oregon/cache/79003739-Photos.pdf
- nrhpAsset: https://npgallery.nps.gov/AssetDetail/NRIS/79003739 

### Evidence read/viewed
Sec7+photos: Eastlake frame house 25x41ft incl rear lean-to, 45-degree shingled front gable variegated shingles bulls-eye window acroterion, drop siding white body dark red trim, rectangular window bays south+east 4 sash each, east hip roof over bay extending to raised NE porch turned posts, central brick stove chimney corbelled cap.

### Iterations
1. Sculpted bespoke form/openings/roof/features from Section 7 + photos (or labelled substitute), rooted in the actual Overture footprint polygon; rendered render1 and compared against photos/text.
2. Fixed largest render-vs-photo/text discrepancies (massing/roof/porch/tower/feature placement, viewpoint, floating or misplaced elements where seen); re-rendered render2 and re-checked.

### Gaps / footprint
Footprint 74m2 smaller than 25x41ft plan, lean-to/bays approximated at edges.
- Footprint mismatch: None
- Unseen/undocumented elevations are inferred only where stated in gaps; uncertainty is labelled rather than smoothed over.

### Independent review (separate reviewer agent)
- Reviewer: separate reviewer agent — did NOT sculpt this model (tranche 8 independent review).
- Method: re-read nomination Section 7 in `conflation/oregon/cache` (substitute/text-only where not digitized, as labelled above), viewed nomination photos/substitute and render2, compared massing/roof/openings/footprint dimensions against text+photos.
- Largest discrepancy fixed: NE porch lacked turned posts and front gable bulls-eye window was a red square; added posts and arched bulls-eye opening.
- Iteration: fix applied in `pipeline/manual/79003739.py`; regenerated `model.gltf`; rendered and re-checked render3 (iteration 3).
- Verdict: **publishable**. Quality over count; no procedural generator used.
