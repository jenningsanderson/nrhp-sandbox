---
nrhp_ref: '91001561'
nrhp_refs_all:
- '91001561'
name: Sharp, Edward F., Residential Ensemble
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 400 and 404 E. Fourth St. and 504 Federal St.
gers_id: cd37c19a-2305-4be1-86fc-65bd9db21d06
status: held
publishable: false
held_reason: HELD ensemble of 3 houses; single matched footprint identity among 400/404 E Fourth + 504
  Federal not established, needs rematch/identification
lon: -121.1819849
lat: 45.5990944
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001561
quality:
  verdict: held
  held_reason: HELD ensemble of 3 houses; single matched footprint identity among 400/404 E Fourth + 504
    Federal not established, needs rematch/identification
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: ensemble-single-footprint-unidentified
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: HELD — HELD ensemble of 3 houses; single matched footprint
    identity among 400/404 E Fourth + 504 Federal not established, needs rematch/identification | Verdict:
    held'
sculpt: sculpt.py
source_script: pipeline/manual/91001561.py
model_file: models/oregon/wasco/models-by-gers/cd37c19a-2305-4be1-86fc-65bd9db21d06.gltf
index: models/oregon/wasco/index.yaml
---

# 91001561 — Sharp, Edward F., Residential Ensemble

400 and 404 E. Fourth St. and 504 Federal St., The Dalles, Wasco County, Oregon.

Status **held** — held: HELD ensemble of 3 houses; single matched footprint identity among 400/404 E Fourth + 504 Federal not established, needs rematch/identification. GERS `cd37c19a-2305-4be1-86fc-65bd9db21d06`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001561.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

ensemble-single-footprint-unidentified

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

Review verdicts: Verdict: HELD — HELD ensemble of 3 houses; single matched footprint identity among 400/404 E Fourth + 504 Federal not established, needs rematch/identification | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001561 — Sharp, Edward F., Residential Ensemble, The Dalles**

Verdict: HELD — HELD ensemble of 3 houses; single matched footprint identity among 400/404 E Fourth + 504 Federal not established, needs rematch/identification
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Sharp ensemble 3 houses (Queen Anne cottage/Craftsman bungalow/Foursquare); matched footprint is one house, modelled Foursquare form hip+dormer+porch from photos
Model: eave 6.4 m, total 9.0 m, floors 2, roof hip, front azimuth 35, GERS cd37c19a-2305-4be1-86fc-65bd9db21d06, footprint area 127 m2, queue height 5.458380222320557, queue floors None, score 78.7. Bespoke features: porch_front(b,FRONT,0.85,2.0,3.2,5); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/91001561.py; models/oregon/by-gers/cd37c19a-2305-4be1-86fc-65bd9db21d06/model.gltf + metadata.json; render1, render2, 91001561-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: held confirmed (3-house ensemble, footprint identity unestablished); front gable pediment added to held model. Regenerated bespoke script (no procedural generator), render3 saved: render3.
