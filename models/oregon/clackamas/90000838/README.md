---
nrhp_ref: '90000838'
nrhp_refs_all:
- '90000838'
name: Wilson, Andrew P., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Milwaukie
address: 11188 SE. 27th Ave.
gers_id: e19be169-008c-422a-b8d5-2f1963de6272
status: finished
publishable: true
held_reason: null
lon: -122.63456493999999
lat: 45.44224878
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000838.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000838.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000838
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
source_script: pipeline/manual/90000838.py
model_file: models/oregon/clackamas/models-by-gers/e19be169-008c-422a-b8d5-2f1963de6272.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.63456493999999
  lat: 45.44224878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000032079c009ea85ec0b02b1cf79cb84640bba58b039ea85ec0701aec9799b846405243c0c69aa85ec0f39ce39299b84640c9a4d0c39aa85ec09eee3cf19cb8464032079c009ea85ec0b02b1cf79cb84640
  bbox:
  - -122.6346444
  - 45.4421867
  - -122.6344461
  - 45.4422902
  index_anchor_offset_m: 1.92
---

# 90000838 — Wilson, Andrew P., House

11188 SE. 27th Ave., Milwaukie, Clackamas County, Oregon.

Status **finished**. GERS `e19be169-008c-422a-b8d5-2f1963de6272`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000838.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**90000838 — Wilson, Andrew P., House, Milwaukie**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Foursquare Craftsman shingle cladding, hipped roof front dormer overhanging eaves outriggers, full-width west front porch clustered square posts wrapping north, rear 2st glass sun porch, regular fenestration; photos west facade, porch detail, north, east sun porch
Model: eave 6.6 m, total 9.2 m, floors 2, roof hip, front azimuth 270, GERS e19be169-008c-422a-b8d5-2f1963de6272, footprint area 177 m2, queue height 6.0, queue floors None, score 77.8. Bespoke features: porch_front(b,FRONT,0.97,2.7,3.3,5); dormers_front(b,FRONT,1,EAVE,TOTAL); band(b,6.25,6.6,'trim',0.2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: full-width porch too shallow; deepened porch, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/90000838.py; models/oregon/by-gers/e19be169-008c-422a-b8d5-2f1963de6272/model.gltf + metadata.json; render1, render2, 90000838-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/90000838-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/90000838-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: full-width porch clustered square posts were absent (flat slab only); added the clustered porch columns under the porch roof, front hip dormer retained.

Regenerated from bespoke `pipeline/manual/90000838.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
