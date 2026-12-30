---
nrhp_ref: 00000804
nrhp_refs_all:
- 00000804
name: Colby, Ernest S. and Clara C., House
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 1219 Columbia Ave.
gers_id: bc8e69c8-d766-441f-b0ff-c6d38dfe957a
status: finished
publishable: true
held_reason: null
lon: -121.5244138
lat: 45.7098384
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000804.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000804.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000804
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
source_script: pipeline/manual/00000804.py
model_file: models/oregon/hood_river/models-by-gers/bc8e69c8-d766-441f-b0ff-c6d38dfe957a.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5244138
  lat: 45.7098384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000e00ed4298f615ec0064ce0d6ddda46406876dd5b91615ec095d8b5bdddda46400f45813e91615ec0739eb12fd9da464087dd770c8f615ec0b58d3f51d9da4640e00ed4298f615ec0064ce0d6ddda4640
  bbox:
  - -121.524497
  - 45.709753
  - -121.524356
  - 45.709895
  index_anchor_offset_m: 1.83
---

# 00000804 — Colby, Ernest S. and Clara C., House

1219 Columbia Ave., Hood River, Hood River County, Oregon.

Status **finished**. GERS `bc8e69c8-d766-441f-b0ff-c6d38dfe957a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000804.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**00000804 — Colby, Ernest S. and Clara C., House, Hood River**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st vernacular Queen Anne, north front intersecting gables/hips pediment fishscale gables, wrap porch Tuscan posts, picture/leaded window; photo north
Model: eave 6.8 m, total 9.8 m, floors 2, roof gable, front azimuth 0, GERS bc8e69c8-d766-441f-b0ff-c6d38dfe957a, footprint area 161 m2, queue height 5.773978233337402, queue floors None, score 78.4. Bespoke features: porch_front(b,FRONT,0.92,2.1,3.3,6); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; axis=EDGE_DIR) -> axis=NORM). Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/00000804.py; models/oregon/by-gers/bc8e69c8-d766-441f-b0ff-c6d38dfe957a/model.gltf + metadata.json; render1, render2, 00000804-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: wrap porch deepened + front gable pediment per north photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
