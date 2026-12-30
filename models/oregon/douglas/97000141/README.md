---
nrhp_ref: '97000141'
nrhp_refs_all:
- '97000141'
name: Hamilton, Judge James Watson, House
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 759 S. E. Kane St.
gers_id: 176bbee4-338a-4fdd-8523-331c9fea42df
status: finished
publishable: true
held_reason: null
lon: -123.34333754
lat: 43.20641338
eave_height_m: 7.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000141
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
source_script: pipeline/manual/97000141.py
model_file: models/oregon/douglas/models-by-gers/176bbee4-338a-4fdd-8523-331c9fea42df.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34333754
  lat: 43.20641338
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c7fc9243fad55ec0513981446e9a4540d9c00c7cfbd55ec0996780666b9a454016a3aeb5f7d55ec036dc91fb679a454005df347df6d55ec0edad92d96a9a4540c7fc9243fad55ec0513981446e9a4540
  bbox:
  - -123.3434744
  - 43.2062983
  - -123.3431695
  - 43.2064901
  index_anchor_offset_m: 2.47
---

# 97000141 — Hamilton, Judge James Watson, House

759 S. E. Kane St., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `176bbee4-338a-4fdd-8523-331c9fea42df`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000141.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**97000141 — Hamilton, Judge James Watson, House, Roseburg**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st+attic Queen Anne hip 3 intersecting gables, bell-cap turret stair tower wrap veranda polygonal bow, shiplap+dark shingle attic/turret; photo west
Model: eave 7.0 m, total 10.5 m, floors 2, roof hip, front azimuth 270, GERS 176bbee4-338a-4fdd-8523-331c9fea42df, footprint area 252 m2, queue height 6.663751125335693, queue floors None, score 78.2. Bespoke features: tower_corner(b,FRONT,-1,3.4,9.4,3.2,octagon=True); porch_front(b,FRONT,0.9,2.1,3.4,6); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/97000141.py; models/oregon/by-gers/176bbee4-338a-4fdd-8523-331c9fea42df/model.gltf + metadata.json; render1, render2, 97000141-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: bell-cap turret raised + wrap veranda deepened per west photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
