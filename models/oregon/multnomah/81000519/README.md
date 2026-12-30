---
nrhp_ref: '81000519'
nrhp_refs_all:
- '81000519'
name: Smith, Mary J. G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2256 NW Johnson St.
gers_id: cfa970b0-8249-40cb-96b1-5b19cfcf6755
status: finished
publishable: true
held_reason: null
lon: -122.6977546
lat: 45.5281495
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000519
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
source_script: pipeline/manual/81000519.py
model_file: models/oregon/multnomah/models-by-gers/cfa970b0-8249-40cb-96b1-5b19cfcf6755.gltf
index: models/oregon/multnomah/index.yaml
---

# 81000519 — Smith, Mary J. G., House

2256 NW Johnson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cfa970b0-8249-40cb-96b1-5b19cfcf6755`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000519.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**81000519 — Smith, Mary J. G., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Colonial Revival 35x68ft north front, bellcast hip, central 2st bow window, full veranda bowed Ionic portico, Palladian dormer; photo north
Model: eave 7.2 m, total 10.0 m, floors 2, roof hip, front azimuth 0, GERS cfa970b0-8249-40cb-96b1-5b19cfcf6755, footprint area 243 m2, queue height 4.919699668884277, queue floors 2, score 78.7. Bespoke features: porch_front(b,FRONT,0.95,2.1,3.5,6); bay_front(b,FRONT,2,EAVE,0.5,3.2); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; porch_front(b,FRONT,0.95 -> porch_front(b,FRONT,1.5. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/81000519.py; models/oregon/by-gers/cfa970b0-8249-40cb-96b1-5b19cfcf6755/model.gltf + metadata.json; render1, render2, 81000519-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: bowed veranda deepened + 2st bow window enlarged per north photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
