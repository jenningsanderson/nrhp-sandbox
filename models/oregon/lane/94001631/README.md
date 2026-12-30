---
nrhp_ref: '94001631'
nrhp_refs_all:
- '94001631'
name: Sutherland, John, House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 83246 Lorane Hwy.
gers_id: 79a06443-db89-43cb-84f4-72734e5e5904
status: finished
publishable: true
held_reason: null
lon: -123.23972736
lat: 43.91821694
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001631.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001631.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001631
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94001631.py
model_file: models/oregon/lane/models-by-gers/79a06443-db89-43cb-84f4-72734e5e5904.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.23972736
  lat: 43.91821694
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d9ae754e58cf5ec0bbc7e3b386f54540bc6df0cf56cf5ec0eb4b80ab86f54540c272dfc556cf5ec0073f16478af54540dfb3644458cf5ec0d7ba794f8af54540d9ae754e58cf5ec0bbc7e3b386f54540
  bbox:
  - -123.2397648
  - 43.9181723
  - -123.2396712
  - 43.9182834
  index_anchor_offset_m: 1.43
---

# 94001631 — Sutherland, John, House

83246 Lorane Hwy., Eugene, Lane County, Oregon.

Status **finished**. GERS `79a06443-db89-43cb-84f4-72734e5e5904`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001631.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- /
- s
- u
- b
- s
- t
- i
- t
- u
- t
- e
- ;
-  
- c
- o
- m
- p
- l
- e
- x
- /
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
- i
- n
-  
- e
- v
- i
- d
- e
- n
- c
- e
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

Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94001631 — Sutherland, John, House, Eugene**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st balloon-frame weatherboard Rural Gothic, east front two doors, full-width east porch 5 beams, 8/12 split-shake gable, single-hung sash; photo east+side
Model: eave 6.2 m, total 8.6 m, floors 2, roof gable, front azimuth 90, GERS 79a06443-db89-43cb-84f4-72734e5e5904, footprint area 90 m2, queue height 4.756575584411621, queue floors None, score 78.9. Bespoke features: porch_front(b,FRONT,0.95,1.9,3.1,5); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/94001631.py; models/oregon/by-gers/79a06443-db89-43cb-84f4-72734e5e5904/model.gltf + metadata.json; render1, render2, 94001631-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: full-width east porch deepened/widened per photo (5-beam porch). Regenerated bespoke script (no procedural generator), render3 saved: render3.
