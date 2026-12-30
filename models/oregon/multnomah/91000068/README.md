---
nrhp_ref: '91000068'
nrhp_refs_all:
- '91000068'
name: Sprouse, John A., Jr., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2826 NW Cumberland Rd.
gers_id: d8966e4c-0b61-4875-9a05-0626923061e0
status: finished
publishable: true
held_reason: null
lon: -122.7087637
lat: 45.5293563
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000068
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
source_script: pipeline/manual/91000068.py
model_file: models/oregon/multnomah/models-by-gers/d8966e4c-0b61-4875-9a05-0626923061e0.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000068 — Sprouse, John A., Jr., House

2826 NW Cumberland Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d8966e4c-0b61-4875-9a05-0626923061e0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**91000068 — Sprouse, John A., Jr., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Colonial wood shingle eaveless gable, west front projecting garage+maid wings, horizontal multi-pane windows, wide brick chimneys, belt course; photo west/rear
Model: eave 6.4 m, total 8.8 m, floors 2, roof gable, front azimuth 270, GERS d8966e4c-0b61-4875-9a05-0626923061e0, footprint area 246 m2, queue height 5.8, queue floors 2, score 78.0. Bespoke features: bay_front(b,FRONT,1,EAVE,0.28,3.2); porch_front(b,FRONT,0.4,1.8,3.0,3); chimneys(b,2,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/91000068.py; models/oregon/by-gers/d8966e4c-0b61-4875-9a05-0626923061e0/model.gltf + metadata.json; render1, render2, 91000068-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: belt course band + eaveless front-gable pediment per west photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
