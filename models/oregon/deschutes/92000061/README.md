---
nrhp_ref: '92000061'
nrhp_refs_all:
- '92000061'
name: Stover, B. A. and Ruth, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 1 NW. Rocklyn Rd.
gers_id: 535cef6c-b732-46cf-9438-710df56c7e3b
status: finished
publishable: true
held_reason: null
lon: -121.31846479999999
lat: 44.060938799999995
eave_height_m: 5.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000061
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
source_script: pipeline/manual/92000061.py
model_file: models/oregon/deschutes/models-by-gers/535cef6c-b732-46cf-9438-710df56c7e3b.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31846479999999
  lat: 44.060938799999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007a6d365662545ec007b13385ce074640bb421f2c63545ec07a8cf2cccb074640227024d060545ec0dac87553ca074640e19a3bfa5f545ec067edb60bcd0746407a6d365662545ec007b13385ce074640
  bbox:
  - -121.318553
  - 44.060862
  - -121.318358
  - 44.06099
  index_anchor_offset_m: 1.6
---

# 92000061 — Stover, B. A. and Ruth, House

1 NW. Rocklyn Rd., Bend, Deschutes County, Oregon.

Status **finished**. GERS `535cef6c-b732-46cf-9438-710df56c7e3b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000061.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**92000061 — Stover, B. A. and Ruth, House, Bend**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Tudor/English Cottage stucco+weatherboard, steep front+perpendicular gables, half-timber gable, grouped dormers, massive brick chimney, lava foundation; photo front entry
Model: eave 5.8 m, total 9.4 m, floors 2, roof gableF, front azimuth 25, GERS 535cef6c-b732-46cf-9438-710df56c7e3b, footprint area 127 m2, queue height None, queue floors None, score 78.7. Bespoke features: porch_front(b,FRONT,0.45,1.7,2.9,3); dormers_front(b,FRONT,3,EAVE,TOTAL); chimneys(b,2,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/92000061.py; models/oregon/by-gers/535cef6c-b732-46cf-9438-710df56c7e3b/model.gltf + metadata.json; render1, render2, 92000061-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: steep front gable pediment + lava-stone base band per photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
