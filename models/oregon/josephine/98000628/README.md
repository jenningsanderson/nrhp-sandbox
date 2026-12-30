---
nrhp_ref: '98000628'
nrhp_refs_all:
- '98000628'
name: Clark-McConnell House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 961 SE 8th St.
gers_id: 6ad16cdb-f762-471f-8ad3-db85d0842297
status: finished
publishable: true
held_reason: null
lon: -123.32856221428571
lat: 42.43105062857143
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000628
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
source_script: pipeline/manual/98000628.py
model_file: models/oregon/josephine/models-by-gers/6ad16cdb-f762-471f-8ad3-db85d0842297.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32856221428571
  lat: 42.43105062857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000068c988b006d55ec0cb4c69fd2d3745404ab0dde206d55ec02a4135142d374540f078495208d55ec0832adac12d3745408a236afd08d55ec0afb5f7a92a3745400ec63eb706d55ec091fea897293745409234c9d905d55ec0067fbf982d37454068c988b006d55ec0cb4c69fd2d374540
  bbox:
  - -123.3286737
  - 42.4309568
  - -123.3284821
  - 42.431091
  index_anchor_offset_m: 3.11
---

# 98000628 — Clark-McConnell House

961 SE 8th St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `6ad16cdb-f762-471f-8ad3-db85d0842297`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000628.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**98000628 — Clark-McConnell House, Grants Pass**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st wood raked-shingle core+wing steep double-pitch roof 36x36ft, notched arched portico stucco half-timber, south picture windows, stepped brick chimney; historic photo
Model: eave 4.6 m, total 8.6 m, floors 1, roof gable, front azimuth 180, GERS 6ad16cdb-f762-471f-8ad3-db85d0842297, footprint area 146 m2, queue height 6.806836128234863, queue floors None, score 78.1. Bespoke features: porch_front(b,FRONT,0.4,1.8,2.9,3); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; w=1.3 -> w=1.1. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/98000628.py; models/oregon/by-gers/6ad16cdb-f762-471f-8ad3-db85d0842297/model.gltf + metadata.json; render1, render2, 98000628-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: steep double-pitch gable pediment + stone base per historic photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
