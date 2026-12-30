---
nrhp_ref: '99000355'
nrhp_refs_all:
- '99000355'
name: Paulson--Gregory House
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 509 S. College
gers_id: aa88fbf7-d740-4d79-bd84-ee123ea6a34c
status: finished
publishable: true
held_reason: null
lon: -122.97318399999999
lat: 45.296403399999996
eave_height_m: 7.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000355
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
source_script: pipeline/manual/99000355.py
model_file: models/oregon/yamhill/models-by-gers/aa88fbf7-d740-4d79-bd84-ee123ea6a34c.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -122.97318399999999
  lat: 45.296403399999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e02c25cb49be5ec0c61858c7f1a54640e02c25cb49be5ec044a2d0b2eea54640295b24ed46be5ec044a2d0b2eea54640295b24ed46be5ec0c61858c7f1a54640e02c25cb49be5ec0c61858c7f1a54640
  bbox:
  - -122.973254
  - 45.296347
  - -122.973079
  - 45.296441
  index_anchor_offset_m: 1.72
---

# 99000355 — Paulson--Gregory House

509 S. College, Newberg, Yamhill County, Oregon.

Status **finished**. GERS `aa88fbf7-d740-4d79-bd84-ee123ea6a34c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000355.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**99000355 — Paulson--Gregory House, Newberg**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st American Foursquare/Prairie yellow brick hollow tile, east front, hip roof boxed overhang eaves, off-centre hip porch brick columns; photo east/side
Model: eave 7.0 m, total 9.4 m, floors 2, roof hip, front azimuth 90, GERS aa88fbf7-d740-4d79-bd84-ee123ea6a34c, footprint area 143 m2, queue height None, queue floors None, score 78.6. Bespoke features: porch_front(b,FRONT,0.5,2.0,3.2,3); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/99000355.py; models/oregon/by-gers/aa88fbf7-d740-4d79-bd84-ee123ea6a34c/model.gltf + metadata.json; render1, render2, 99000355-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: off-centre hip porch enlarged + boxed-eave trim band per east photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
