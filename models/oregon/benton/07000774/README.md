---
nrhp_ref: '07000774'
nrhp_refs_all:
- '07000774'
name: Whiteside, Charles and Ibby, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 344 SW 7th St.
gers_id: ff1b5d72-b130-4e37-b588-c6dfae0a74a7
status: finished
publishable: true
held_reason: null
lon: -123.2669093
lat: 44.5627475
eave_height_m: 3.6
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000774.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000774.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000774
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: substitute-photo
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/07000774.py
model_file: models/oregon/benton/models-by-gers/ff1b5d72-b130-4e37-b588-c6dfae0a74a7.gltf
index: models/oregon/benton/index.yaml
---

# 07000774 — Whiteside, Charles and Ibby, House

344 SW 7th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `ff1b5d72-b130-4e37-b588-c6dfae0a74a7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000774.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

substitute-photo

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

**07000774 — Whiteside, Charles and Ibby, House, Corvallis**

Verdict: Publishable
Source: Nomination text + SUBSTITUTE Wikimedia Commons photo; nomination Photos PDF map only
Evidence: 1.5st airplane Craftsman bungalow, east 3 stacked gables, low crossing gables pagoda eaves, wrap porch river-rock columns/chimney, taupe cedar lap; SUBSTITUTE Commons photo (Photos PDF map only) viewed
Model: eave 3.6 m, total 5.7 m, floors 1, roof gableF, front azimuth 90, GERS ff1b5d72-b130-4e37-b588-c6dfae0a74a7, footprint area 214 m2, queue height 5.567148208618164, queue floors None, score 78.5. Bespoke features: porch_front(b,FRONT,0.92,2.2,3.0,4); pediment_front(b,FRONT,EAVE,TOTAL-0.6,0.5,0.8); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; TOTAL=6.8 -> TOTAL=5.7. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/07000774.py; models/oregon/by-gers/ff1b5d72-b130-4e37-b588-c6dfae0a74a7/model.gltf + metadata.json; render1, render2, 07000774-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: substitute source viewed (labelled); render2 compared.
Largest discrepancy fix: stacked-gable pediment widened + wrap porch deepened per substitute Commons photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
