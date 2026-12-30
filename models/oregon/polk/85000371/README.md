---
nrhp_ref: '85000371'
nrhp_refs_all:
- '85000371'
name: Davidson, Dr. John E. and Mary D., House
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 887 Monmouth St.
gers_id: ab928223-e816-4e30-b24b-285c6a102c2c
status: finished
publishable: true
held_reason: null
lon: -123.19625719999999
lat: 44.85088242
eave_height_m: 4.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000371.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000371.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000371
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: Publishable after independent review.
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/85000371.py
model_file: models/oregon/polk/models-by-gers/ab928223-e816-4e30-b24b-285c6a102c2c.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.19625719999999
  lat: 44.85088242
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ec9f4c4890cc5ec0b74f7dd6eb6c464004f9235690cc5ec001704793e66c4640bd80a8458ecc5ec072b55f88e66c4640dbc765378ecc5ec093d5becaeb6c4640ec9f4c4890cc5ec0b74f7dd6eb6c4640
  bbox:
  - -123.1963096
  - 44.8507853
  - -123.1961802
  - 44.8509472
  index_anchor_offset_m: 2.04
---

# 85000371 — Davidson, Dr. John E. and Mary D., House

887 Monmouth St., Independence, Polk County, Oregon.

Status **finished**. GERS `ab928223-e816-4e30-b24b-285c6a102c2c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000371.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- ;
-  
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

Review verdicts: Verdict: Publishable | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000371 — Davidson, Dr. John E. and Mary D., House, Independence**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Gothic Revival T-plan front 16x40ft parallel street sharp 45deg roof central gable 3 bays + west 1st bay, Eastlake front porch c1890 turned posts brackets wrapping NE, rear wing flanking porches south band additions, stove chimneys; photos north front, porch detail, NE corner, east, rear
Model: eave 4.4 m, total 8.2 m, floors 1, roof gable-side, front azimuth 0, GERS ab928223-e816-4e30-b24b-285c6a102c2c, footprint area 178 m2, queue height 4.810701847076416, queue floors None, score 77.5. Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.42,depth=0.9); porch_front(b,FRONT,0.97,2.7,3.2,6)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: Eastlake porch too shallow; deepened porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/85000371.py; models/oregon/by-gers/ab928223-e816-4e30-b24b-285c6a102c2c/model.gltf + metadata.json; render1, render2, 85000371-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/85000371-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/85000371-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: central front gable punctuating the long front under-read; narrowed/deepened it to the photo proportion over the Eastlake wraparound porch.

Regenerated from bespoke `pipeline/manual/85000371.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
