---
nrhp_ref: '96000623'
nrhp_refs_all:
- '96000623'
name: Roesch Building
state: oregon
county: Union
county_slug: union
city: La Grande
address: 105 Fir St.
gers_id: db4e0acd-d414-48da-970c-c54b34443dc0
status: finished
publishable: true
held_reason: null
lon: -118.0928525
lat: 45.32669318571429
eave_height_m: 25.0
total_height_m: 26.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000623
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
source_script: pipeline/manual/96000623.py
model_file: models/oregon/union/models-by-gers/db4e0acd-d414-48da-970c-c54b34443dc0.gltf
index: models/oregon/union/index.yaml
anchor:
  lon: -118.0928525
  lat: 45.32669318571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000449f3479ef855dc0b7fb0bf3d4a946401fee8f9cf1855dc0f1f3df83d7a946400bcd1a61f6855dc031a072a7cfa94640f6b6990af1855dc028525040c9a94640dfc2baf1ee855dc01a9826b6cca94640198ae024f2855dc0542e9e8bd0a94640449f3479ef855dc0b7fb0bf3d4a94640
  bbox:
  - -118.0931628
  - 45.3264542
  - -118.092709
  - 45.3268895
  index_anchor_offset_m: 13.07
---

# 96000623 — Roesch Building

105 Fir St., La Grande, Union County, Oregon.

Status **finished**. GERS `db4e0acd-d414-48da-970c-c54b34443dc0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000623.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**96000623 — Roesch Building, La Grande**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 7st Roesch brick/concrete frame, ground 14ft +12ft stories, tripartite street facades, parapet, retail storefronts; photo NW/SW
Model: eave 25.0 m, total 26.2 m, floors 7, roof flat, front azimuth 315, GERS db4e0acd-d414-48da-970c-c54b34443dc0, footprint area 784 m2, queue height None, queue floors 7, score 78.4. Bespoke features: band(b,4.3,4.7,'trim',0.15); crests(b,FRONT,EAVE,8)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/96000623.py; models/oregon/by-gers/db4e0acd-d414-48da-970c-c54b34443dc0/model.gltf + metadata.json; render1, render2, 96000623-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: retail storefront awning + parapet band per NW/SW photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
