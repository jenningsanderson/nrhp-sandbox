---
nrhp_ref: '06000725'
nrhp_refs_all:
- '06000725'
name: Poultry Building and Incubator House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 800 SW Washington Ave.
gers_id: ee743d54-9307-442a-a089-d68c6e41a02c
status: finished
publishable: true
held_reason: null
lon: -123.2682639
lat: 44.5616559
eave_height_m: 7.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000725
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
source_script: pipeline/manual/06000725.py
model_file: models/oregon/benton/models-by-gers/ee743d54-9307-442a-a089-d68c6e41a02c.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.2682639
  lat: 44.5616559
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fcb1fff029d15ec085f87601e5474640aef4da6c2cd15ec06c544c4ae64746409bb45f2d2dd15ec0c18c2958e3474640ea7184b12ad15ec045717d0ee2474640fcb1fff029d15ec085f87601e5474640
  bbox:
  - -123.2683824
  - 44.5615862
  - -123.2681849
  - 44.5617154
  index_anchor_offset_m: 1.66
---

# 06000725 — Poultry Building and Incubator House

800 SW Washington Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `ee743d54-9307-442a-a089-d68c6e41a02c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000725.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**06000725 — Poultry Building and Incubator House, Corvallis**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st+daylight basement square wood Poultry Building, elevated entry porch, aligned tall windows transoms, entablature belt, low hip; Incubator House separate not in footprint; historic photos
Model: eave 7.6 m, total 9.2 m, floors 2, roof hip, front azimuth 180, GERS ee743d54-9307-442a-a089-d68c6e41a02c, footprint area 136 m2, queue height None, queue floors None, score 78.5. Bespoke features: porch_front(b,FRONT,0.38,1.8,3.2,3); band(b,3.6,3.95,'trim',0.14); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; spacing=2.7,w=1.3 -> spacing=3.2,w=1.0. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/06000725.py; models/oregon/by-gers/ee743d54-9307-442a-a089-d68c6e41a02c/model.gltf + metadata.json; render1, render2, 06000725-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: elevated entry porch deepened/raised + entablature band per historic photos. Regenerated bespoke script (no procedural generator), render3 saved: render3.
