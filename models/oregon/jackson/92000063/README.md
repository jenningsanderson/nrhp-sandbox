---
nrhp_ref: '92000063'
nrhp_refs_all:
- '92000063'
name: Pedigrift, S. and Sarah J., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 407 Scenic Ave.
gers_id: c1afa764-37b2-4b2b-a5c0-98cec0005557
status: finished
publishable: true
held_reason: null
lon: -122.72328042
lat: 42.20373356
eave_height_m: 5.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000063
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
source_script: pipeline/manual/92000063.py
model_file: models/oregon/jackson/models-by-gers/c1afa764-37b2-4b2b-a5c0-98cec0005557.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.72328042
  lat: 42.20373356
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000009969561149ae5ec020370d9b121a45407506a11749ae5ec0b34698fd151a45408cf7e3f64bae5ec090ccd9f1151a4540af5a99f04bae5ec0fcbc4e8f121a45409969561149ae5ec020370d9b121a4540
  bbox:
  - -122.7233865
  - 42.2036914
  - -122.7232097
  - 42.2037961
  index_anchor_offset_m: 1.85
---

# 92000063 — Pedigrift, S. and Sarah J., House

407 Scenic Ave., Ashland, Jackson County, Oregon.

Status **finished**. GERS `c1afa764-37b2-4b2b-a5c0-98cec0005557`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**92000063 — Pedigrift, S. and Sarah J., House, Ashland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Queen Anne/Eastlake double-bay front, east paired gabled bay windows, truncated hip 5 dormers, porch spindlework, 32x40ft; photo east
Model: eave 5.0 m, total 8.2 m, floors 1, roof hip, front azimuth 90, GERS c1afa764-37b2-4b2b-a5c0-98cec0005557, footprint area 166 m2, queue height 6.307669639587402, queue floors None, score 78.2. Bespoke features: bay_front(b,FRONT,1,EAVE,0.28,2.7); bay_front(b,FRONT,1,EAVE,0.72,2.7); porch_front(b,FRONT,0.45,1.9,3.1,4); dormers_front(b,FRONT,3,EAVE,TOTAL); chimneys(b,2,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/92000063.py; models/oregon/by-gers/c1afa764-37b2-4b2b-a5c0-98cec0005557/model.gltf + metadata.json; render1, render2, 92000063-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: paired gabled bays enlarged + porch widened per east photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
