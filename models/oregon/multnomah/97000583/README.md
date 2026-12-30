---
nrhp_ref: '97000583'
nrhp_refs_all:
- '97000583'
name: Spies--Robinson House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2424 NE. Seventeenth Ave.
gers_id: 59532f9a-1176-46b1-9dd7-368ce535484b
status: finished
publishable: true
held_reason: null
lon: -122.64803759285714
lat: 45.540062142857145
eave_height_m: 6.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000583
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
source_script: pipeline/manual/97000583.py
model_file: models/oregon/multnomah/models-by-gers/59532f9a-1176-46b1-9dd7-368ce535484b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64803759285714
  lat: 45.540062142857145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000e00000008008e3d7ba95ec07da6a84423c546401421753b7ba95ec0fcbf8f0f1fc54640fd8282f77aa95ec0fcbf8f0f1fc54640fd8282f77aa95ec0eaf8799d1ec54640da53179579a95ec01478279f1ec54640da53179579a95ec049b9fb1c1fc546400360973c79a95ec0de78d21d1fc54640ce667a2e78a95ec0de78d21d1fc546402e86bc2f78a95ec013e2804c21c5464028e08dbb77a95ec0a8a1574d21c54640f23ff9bb77a95ec0b9aaecbb22c5464057056a3178a95ec0b9aaecbb22c546402265d53178a95ec03be52c4723c5464008008e3d7ba95ec07da6a84423c54640
  bbox:
  - -122.648147
  - 45.5399968
  - -122.6479329
  - 45.5401391
  index_anchor_offset_m: 2.23
---

# 97000583 — Spies--Robinson House

2424 NE. Seventeenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `59532f9a-1176-46b1-9dd7-368ce535484b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000583.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**97000583 — Spies--Robinson House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Prairie brick, east front 3 bays ribbon casements, low hip broad eaves, 1st side wings/porch bays, string courses; photo east
Model: eave 6.8 m, total 8.2 m, floors 2, roof hip, front azimuth 90, GERS 59532f9a-1176-46b1-9dd7-368ce535484b, footprint area 227 m2, queue height 7.9, queue floors 2, score 78.8. Bespoke features: porch_front(b,FRONT,0.4,1.7,3.0,3); band(b,EAVE-0.5,EAVE-0.15,'trim',0.14); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/97000583.py; models/oregon/by-gers/59532f9a-1176-46b1-9dd7-368ce535484b/model.gltf + metadata.json; render1, render2, 97000583-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: Prairie string-course band + wider porch per east photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
