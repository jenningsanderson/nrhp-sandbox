---
nrhp_ref: '88001243'
nrhp_refs_all:
- '88001243'
name: Marion County Housing Committee Demonstration House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 140 Wilson St., S
gers_id: 16fcb5b9-3ffb-4944-848a-cb32a88f3808
status: finished
publishable: true
held_reason: null
lon: -123.04481056
lat: 44.92807942
eave_height_m: 3.4
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001243.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001243.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001243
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
source_script: pipeline/manual/88001243.py
model_file: models/oregon/marion/models-by-gers/16fcb5b9-3ffb-4944-848a-cb32a88f3808.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04481056
  lat: 44.92807942
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f428a61cddc25ec021e5cc1bcc764640ff9cddb5dfc25ec04a928c41cc7646400bd5cdc5dfc25ec051e56a1aca7646400061962cddc25ec02838abf4c9764640f428a61cddc25ec021e5cc1bcc764640
  bbox:
  - -123.044908
  - 44.9280382
  - -123.0447456
  - 44.9281084
  index_anchor_offset_m: 1.45
---

# 88001243 — Marion County Housing Committee Demonstration House

140 Wilson St., S, Salem, Marion County, Oregon.

Status **finished**. GERS `16fcb5b9-3ffb-4944-848a-cb32a88f3808`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88001243.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**88001243 — Marion County Housing Committee Demonstration House, Salem**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Cape Cod Colonial weatherboard, central block N-S gables + front wing east gable (cross-gable read), facade bay 3 centre +2 side 8-light windows, 6/6 sash louvered shutters, recessed formal wing entrance Tuscan architrave, asphalt shingle roof, interior chimney at gable junction, rear studio additions; photos historic completed north front + earlier cottage
Model: eave 3.4 m, total 6.2 m, floors 1, roof gable-front, front azimuth 0, GERS 16fcb5b9-3ffb-4944-848a-cb32a88f3808, footprint area 91 m2, queue height 5.028465270996094, queue floors None, score 77.9. Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-0.4,width_frac=0.5,depth=0.6); bay_front(b,FRONT,1,EAVE,side=0.5,size=3.2); columns_front(b,FRONT,2,2.9,depth=0.9,width_frac=0.2,r=0.2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: cross-gable + facade bay under-read; enlarged pediment gable + bay, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/88001243.py; models/oregon/by-gers/16fcb5b9-3ffb-4944-848a-cb32a88f3808/model.gltf + metadata.json; render1, render2, 88001243-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/88001243-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/88001243-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: facade window bay was an oversize dark block swallowing the recessed formal entrance; narrowed the bay and pulled the entrance architrave columns in to the facade.

Regenerated from bespoke `pipeline/manual/88001243.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
