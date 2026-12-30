---
nrhp_ref: '89000051'
nrhp_refs_all:
- '89000051'
name: Watson, John N. and Cornelia, House
state: oregon
county: Lake
county_slug: lake
city: Lakeview
address: 5 N. H St.
gers_id: 6dc49b39-187e-4055-8088-a7fbf21337c9
status: finished
publishable: true
held_reason: null
lon: -120.34865332222222
lat: 42.18968433333333
eave_height_m: 4.0
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000051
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
source_script: pipeline/manual/89000051.py
model_file: models/oregon/lake/models-by-gers/6dc49b39-187e-4055-8088-a7fbf21337c9.gltf
index: models/oregon/lake/index.yaml
anchor:
  lon: -120.34865332222222
  lat: 42.18968433333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000c55cad6e50165ec0e6d5ef7849184540e22a059351165ec0a514747b491845406bc9f49551165ec083024a9e46184540369f292a51165ec0ee42739d4618454095be6b2b51165ec02a615c60451845404f04711e4e165ec08364a6594518454091c5ec1b4e165ec01760c4e347184540247cef6f50165ec094ddcce847184540c55cad6e50165ec0e6d5ef7849184540
  bbox:
  - -120.3487296
  - 42.1896164
  - -120.3485174
  - 42.1897425
  index_anchor_offset_m: 2.69
---

# 89000051 — Watson, John N. and Cornelia, House

5 N. H St., Lakeview, Lake County, Oregon.

Status **finished**. GERS `6dc49b39-187e-4055-8088-a7fbf21337c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000051.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**89000051 — Watson, John N. and Cornelia, House, Lakeview**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st 32x48ft Watson cottage truncated hip false monitor, east gable pavilion beveled bay offset, wrap porch gablet scroll brackets, corbelled chimneys; photo east
Model: eave 4.0 m, total 7.0 m, floors 1, roof hip, front azimuth 90, GERS 6dc49b39-187e-4055-8088-a7fbf21337c9, footprint area 172 m2, queue height 5.63252592086792, queue floors None, score 78.1. Bespoke features: bay_front(b,FRONT,1,EAVE,0.65,2.9); porch_front(b,FRONT,0.55,2.0,3.0,4); pediment_front(b,FRONT,EAVE,TOTAL-0.4,0.45,0.7); chimneys(b,2,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; TOTAL=6.2 -> TOTAL=7.0. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/89000051.py; models/oregon/by-gers/6dc49b39-187e-4055-8088-a7fbf21337c9/model.gltf + metadata.json; render1, render2, 89000051-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: wrap porch deepened + gablet pediment enlarged per east photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
