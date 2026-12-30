---
nrhp_ref: '97000129'
nrhp_refs_all:
- '97000129'
name: Senate Court Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 203--223 N.E. 22nd Ave.
gers_id: e4b14377-b1c1-492a-be15-d728f638e8a9
status: finished
publishable: true
held_reason: null
lon: -122.6440948
lat: 45.5245295
eave_height_m: 7.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000129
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
source_script: pipeline/manual/97000129.py
model_file: models/oregon/multnomah/models-by-gers/e4b14377-b1c1-492a-be15-d728f638e8a9.gltf
index: models/oregon/multnomah/index.yaml
---

# 97000129 — Senate Court Apartments

203--223 N.E. 22nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e4b14377-b1c1-492a-be15-d728f638e8a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000129.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**97000129 — Senate Court Apartments, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Colonial brick U-plan courtyard apartments, hip roof box cornice, pedimented attic dormers, 2st recessed portico paired Tuscan columns, shallow oriel bays; photo courtyard+street
Model: eave 7.0 m, total 9.0 m, floors 2, roof hip, front azimuth 90, GERS e4b14377-b1c1-492a-be15-d728f638e8a9, footprint area 858 m2, queue height 7.5, queue floors None, score 78.7. Bespoke features: columns_front(b,FRONT,6,6.2,1.6,0.4); pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.42,0.6); dormers_front(b,FRONT,4,EAVE,TOTAL); bay_front(b,FRONT,2,EAVE,0.25,2.6); bay_front(b,FRONT,2,EAVE,0.75,2.6)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/97000129.py; models/oregon/by-gers/e4b14377-b1c1-492a-be15-d728f638e8a9/model.gltf + metadata.json; render1, render2, 97000129-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: recessed 2st portico columns raised per courtyard photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
