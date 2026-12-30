---
nrhp_ref: '86002909'
nrhp_refs_all:
- '86002909'
name: Ellis--Hampton House
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 711 S.E. Byers Ave.
gers_id: 3b0e9226-4d96-49e3-9a46-1041588e491c
status: finished
publishable: true
held_reason: null
lon: -118.78002430000001
lat: 45.675364220000006
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002909.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002909.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002909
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
source_script: pipeline/manual/86002909.py
model_file: models/oregon/umatilla/models-by-gers/3b0e9226-4d96-49e3-9a46-1041588e491c.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78002430000001
  lat: 45.675364220000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a53d14bbecb15dc0cb14731074d64640e61599caecb15dc0d3b540cc6fd646402f41fcb2eab15dc0f1fcfdbd6fd64640ed6877a3eab15dc0549c590174d64640a53d14bbecb15dc0cb14731074d64640
  bbox:
  - -118.7800776
  - 45.6752851
  - -118.7799462
  - 45.675417
  index_anchor_offset_m: 1.75
---

# 86002909 — Ellis--Hampton House

711 S.E. Byers Ave., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `3b0e9226-4d96-49e3-9a46-1041588e491c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002909.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**86002909 — Ellis--Hampton House, Pendleton**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Colonial Revival T-plan drop-lap siding basalt foundation, hip roof flat widows-walk crown, south 3-rank central hall facade classical entablature pilasters, 1st Roman Doric portico bowed centre half facade, side porch east, single corbelled chimney; photos south front, portico, east side porch, rear
Model: eave 6.8 m, total 9.2 m, floors 2, roof hip, front azimuth 180, GERS 3b0e9226-4d96-49e3-9a46-1041588e491c, footprint area 144 m2, queue height 6.138465404510498, queue floors None, score 77.4. Bespoke features: columns_front(b,FRONT,4,3.7,depth=2.5,width_frac=0.55,r=0.34); balconies_front(b,FRONT,2,EAVE,count=1); band(b,6.4,6.8,'trim',0.18); b.box('trim',b.cx,b.cy,TOTAL-0.3,TOTAL+0.35,4.2,4.2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: Doric portico invisible at scale; deepened/widened columns, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/86002909.py; models/oregon/by-gers/3b0e9226-4d96-49e3-9a46-1041588e491c/model.gltf + metadata.json; render1, render2, 86002909-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/86002909-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/86002909-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: flat widow's-walk crown was a plain slab; reduced the crown to the flat roof area, Roman Doric bowed portico retained.

Regenerated from bespoke `pipeline/manual/86002909.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
