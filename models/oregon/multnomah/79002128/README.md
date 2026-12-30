---
nrhp_ref: '79002128'
nrhp_refs_all:
- '79002128'
name: Brainard, William E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5332 SE Morrison St.
gers_id: 293646c0-8c30-4e28-8ef1-8ba77e11082b
status: finished
publishable: true
held_reason: null
lon: -122.60811829090909
lat: 45.51729935454546
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002128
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
source_script: pipeline/manual/79002128.py
model_file: models/oregon/multnomah/models-by-gers/293646c0-8c30-4e28-8ef1-8ba77e11082b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.60811829090909
  lat: 45.51729935454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000293fa9f6e9a65ec0f7425c9434c24640ffbffbf4e9a65ec02a02f79738c246408ea8f523eaa65ec013c0289c38c24640a65df179eaa65ec0725298f738c246409fdc007deca65ec0efcfa0fc38c24640abfde77aeca65ec0cc2d084037c246403ae6e1a9eca65ec0b4eb394437c246404507c9a7eca65ec06d872b0c36c24640284dde5beca65ec044087e0a36c24640876c205deca65ec0df008e9834c24640293fa9f6e9a65ec0f7425c9434c24640
  bbox:
  - -122.6081948
  - 45.5172296
  - -122.6080296
  - 45.5173641
  index_anchor_offset_m: 0.88
---

# 79002128 — Brainard, William E., House

5332 SE Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `293646c0-8c30-4e28-8ef1-8ba77e11082b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002128.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**79002128 — Brainard, William E., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Italianate Villa 2.5st frame 36x40ft +4ft bays, hipped composition roof bracketed eaves, paired 2st slanted front bays, west square bay, roofed front porch deck/railings double doors, central hipped dormers front+west, east outside chimney +2 roof chimneys; colour photo east/north elevations blue-grey siding
Model: eave 7.0 m, total 9.6 m, floors 2, roof hip, front azimuth 0, GERS 293646c0-8c30-4e28-8ef1-8ba77e11082b, footprint area 177 m2, queue height 11.5, queue floors 3, score 77.9. Bespoke features: bay_front(b,FRONT,2,EAVE,side=0.24,size=3.0); bay_front(b,FRONT,2,EAVE,side=0.76,size=3.0); porch_front(b,FRONT,0.42,2.0,3.3,4); dormers_front(b,FRONT,1,EAVE,TOTAL); band(b,6.65,7.0,'trim',0.18)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: paired slanted bays/porch too flush, chimneys buried; enlarged bays+porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/79002128.py; models/oregon/by-gers/293646c0-8c30-4e28-8ef1-8ba77e11082b/model.gltf + metadata.json; render1, render2, 79002128-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/79002128-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/79002128-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: paired two-storey slanted front bays under-read and the three chimneys rendered in pale wall colour; enlarged both bays and made the chimneys dark brick.

Regenerated from bespoke `pipeline/manual/79002128.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
