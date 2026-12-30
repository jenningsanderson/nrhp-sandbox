---
nrhp_ref: '93001569'
nrhp_refs_all:
- '93001569'
name: Stewart, LaSells D., House
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 1807 E. Main St.
gers_id: 3c0a345a-a163-40a8-99ca-87ae2448c141
status: finished
publishable: true
held_reason: null
lon: -123.04845882857144
lat: 43.79700412857143
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001569.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001569.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001569
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: Publishable after independent review.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93001569.py
model_file: models/oregon/lane/models-by-gers/3c0a345a-a163-40a8-99ca-87ae2448c141.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.04845882857144
  lat: 43.79700412857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000edf318e519c35ec09822afbd05e645404bdf104f1bc35ec06ea301bc05e64540f8e0b54b1bc35ec0db65643502e64540c3b986191ac35ec09aa4e83702e64540ac7df09018c35ec058e36c3a02e6454029fbf89518c35ec0c2a15cbf05e64540edf318e519c35ec09822afbd05e64540
  bbox:
  - -123.0485418
  - 43.7969424
  - -123.0483744
  - 43.7970504
  index_anchor_offset_m: 0.84
---

# 93001569 — Stewart, LaSells D., House

1807 E. Main St., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `3c0a345a-a163-40a8-99ca-87ae2448c141`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001569.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- u
- n
- s
- e
- e
- n
-  
- e
- l
- e
- v
- a
- t
- i
- o
- n
- s
-  
- i
- n
- f
- e
- r
- r
- e
- d
-  
- p
- l
- a
- i
- n
- ;
-  
- s
- e
- c
- o
- n
- d
- a
- r
- y
-  
- b
- a
- y
-  
- r
- h
- y
- t
- h
- m
-  
- i
- n
- f
- e
- r
- r
- e
- d
- ;
-  
- c
- o
- l
- o
- u
- r
- s
-  
- i
- n
- f
- e
- r
- r
- e
- d
-  
- w
- h
- e
- r
- e
-  
- B
- &
- W
- ;
-  
- e
- n
- s
- e
- m
- b
- l
- e
-  
- s
- e
- c
- o
- n
- d
- a
- r
- y
-  
- b
- u
- i
- l
- d
- i
- n
- g
- s
-  
- n
- o
- t
-  
- i
- n
-  
- m
- a
- t
- c
- h
- e
- d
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
- n
- o
- t
- e
- d
-  
- w
- h
- e
- r
- e
-  
- a
- p
- p
- l
- i
- c
- a
- b
- l
- e

## Judge / review summary

Review verdicts: Verdict: Publishable | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001569 — Stewart, LaSells D., House, Cottage Grove**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st clapboard bungalow, north 3-bay facade, jerkinhead side-gable composition roof, central jerkinhead front dormer, rear shed dormer, boxed eaves, brick chimney by dormer valley; photos front/front-oblique/side
Model: eave 3.6 m, total 6.8 m, floors 1, roof gable-side, front azimuth 0, GERS 3c0a345a-a163-40a8-99ca-87ae2448c141, footprint area 160 m2, queue height 5.411159038543701, queue floors None, score 78.0. Bespoke features: dormers_front(b,FRONT,1,EAVE,TOTAL); porch_front(b,FRONT,0.34,1.7,2.9,2); band(b,3.35,3.6,'trim',0.14)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: central dormer/porch too small, chimney buried; widened porch, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/93001569.py; models/oregon/by-gers/3c0a345a-a163-40a8-99ca-87ae2448c141/model.gltf + metadata.json; render1, render2, 93001569-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/93001569-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/93001569-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: central jerkinhead dormer and gabled entry porch read as a tiny dormer/flat slab in render2; rebuilt it as a broad central dormer at the photo proportions.

Regenerated from bespoke `pipeline/manual/93001569.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
