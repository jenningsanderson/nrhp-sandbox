---
nrhp_ref: '07001507'
nrhp_refs_all:
- '07001507'
name: Christian, Daniel and Catherine, House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 170 E. 12th Ave.
gers_id: 435d1c91-6375-43a5-8c61-ee1440c9482b
status: finished
publishable: true
held_reason: null
lon: -123.09019714285715
lat: 44.04641471428572
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001507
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
source_script: pipeline/manual/07001507.py
model_file: models/oregon/lane/models-by-gers/435d1c91-6375-43a5-8c61-ee1440c9482b.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09019714285715
  lat: 44.04641471428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000007000000b29defa7c6c55ec02aaa7ea5f30546406bd784b4c6c55ec0923f1878ee054640a723809bc5c55ec0923f1878ee054640bf654e97c5c55ec0bbd23252ef054640f5da6cacc4c55ec0eb56cf49ef054640245f09a4c4c55ec089b2b794f3054640b29defa7c6c55ec02aaa7ea5f3054640
  bbox:
  - -123.090253
  - 44.04634
  - -123.090127
  - 44.046498
  index_anchor_offset_m: 1.9
---

# 07001507 — Christian, Daniel and Catherine, House

170 E. 12th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `435d1c91-6375-43a5-8c61-ee1440c9482b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001507.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**07001507 — Christian, Daniel and Catherine, House, Eugene**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Classical Revival side-gable irregular plan rear additions, north full-width porch square posts shallow hip, lap siding wide entablature; historic photos front/side
Model: eave 5.4 m, total 7.0 m, floors 2, roof gable, front azimuth 0, GERS 435d1c91-6375-43a5-8c61-ee1440c9482b, footprint area 160 m2, queue height 6.040712356567383, queue floors None, score 78.6. Bespoke features: porch_front(b,FRONT,0.95,2.0,3.0,3); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; EAVE=4.6 -> EAVE=5.4. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/07001507.py; models/oregon/by-gers/435d1c91-6375-43a5-8c61-ee1440c9482b/model.gltf + metadata.json; render1, render2, 07001507-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: lowered to 1.5st massing (EAVE 5.4->4.6, TOTAL 7.0->6.4) + full-width porch widened per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
