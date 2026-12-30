---
nrhp_ref: '97000587'
nrhp_refs_all:
- '97000587'
name: Nelson, Carl E., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 960 E. St. NE
gers_id: 70eab968-62f6-484a-91ce-225d8e2d3bd3
status: finished
publishable: true
held_reason: null
lon: -123.02505837142857
lat: 44.94721394285715
eave_height_m: 4.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000587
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
source_script: pipeline/manual/97000587.py
model_file: models/oregon/marion/models-by-gers/70eab968-62f6-484a-91ce-225d8e2d3bd3.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.02505837142857
  lat: 44.94721394285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000ac4c423399c15ec06891ed7c3f794640394371c79bc15ec0092758d240794640275f1ad09cc15ec093a641d13c79464069b3a0e69ac15ec0ffa4ebd33b794640d53b81559ac15ec0870cf5053e79464005f1cbaa99c15ec07b78e0ad3d794640ac4c423399c15ec06891ed7c3f794640
  bbox:
  - -123.0251961
  - 44.9471383
  - -123.0249756
  - 44.9472907
  index_anchor_offset_m: 2.08
---

# 97000587 — Nelson, Carl E., House

960 E. St. NE, Salem, Marion County, Oregon.

Status **finished**. GERS `70eab968-62f6-484a-91ce-225d8e2d3bd3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000587.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**97000587 — Nelson, Carl E., House, Salem**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st English Cottage shingle siding main 34x32ft + polygonal west bay + south sunroom/sewing additions, high jerkinhead cross gables crockets, hip/shed dormers, multi-light casement banks, projecting gabled entrance/breakfast east offset braced hood stoop, garage separate; photos street facade, south sunroom, west bay, garage
Model: eave 4.4 m, total 8.0 m, floors 1, roof gable-side, front azimuth 0, GERS 70eab968-62f6-484a-91ce-225d8e2d3bd3, footprint area 164 m2, queue height 5.1328582763671875, queue floors None, score 77.7. Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-0.3,width_frac=0.5,depth=0.9); dormers_front(b,FRONT,2,EAVE,TOTAL); bay_front(b,FRONT,1,EAVE,side=0.25,size=3.6); porch_front(b,FRONT,0.3,1.4,2.9,2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: dormer rhythm sparse; third dormer, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/97000587.py; models/oregon/by-gers/70eab968-62f6-484a-91ce-225d8e2d3bd3/model.gltf + metadata.json; render1, render2, 97000587-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/97000587-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/97000587-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: three dormer blobs crowded the jerkinhead cross gable (text: hip/shed dormers, plural but subordinate); reduced to two and enlarged the polygonal west bay.

Regenerated from bespoke `pipeline/manual/97000587.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
