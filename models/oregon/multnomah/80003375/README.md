---
nrhp_ref: '80003375'
nrhp_refs_all:
- '80003375'
name: Sprague-Marshall-Bowie House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2234 NW Johnson St.
gers_id: 86ca1ea4-8c70-4299-a1d5-663954147bbc
status: finished
publishable: true
held_reason: null
lon: -122.6973335
lat: 45.5281707
eave_height_m: 7.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003375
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
source_script: pipeline/manual/80003375.py
model_file: models/oregon/multnomah/models-by-gers/86ca1ea4-8c70-4299-a1d5-663954147bbc.gltf
index: models/oregon/multnomah/index.yaml
---

# 80003375 — Sprague-Marshall-Bowie House

2234 NW Johnson St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `86ca1ea4-8c70-4299-a1d5-663954147bbc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003375.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**80003375 — Sprague-Marshall-Bowie House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Italianate slant-bay front, paired entry doors covered porch wrap east, square posts brackets flat porch roof, bracketed cornice; photo front/side
Model: eave 7.2 m, total 9.0 m, floors 2, roof hip, front azimuth 0, GERS 86ca1ea4-8c70-4299-a1d5-663954147bbc, footprint area 164 m2, queue height 6.1, queue floors 2, score 78.1. Bespoke features: bay_front(b,FRONT,2,EAVE,0.65,3.0); porch_front(b,FRONT,0.6,2.0,3.4,4); band(b,EAVE-0.55,EAVE-0.1,'trim',0.16); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/80003375.py; models/oregon/by-gers/86ca1ea4-8c70-4299-a1d5-663954147bbc/model.gltf + metadata.json; render1, render2, 80003375-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: slant bay enlarged + covered porch widened per front photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
