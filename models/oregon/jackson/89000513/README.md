---
nrhp_ref: '89000513'
nrhp_refs_all:
- '89000513'
name: Women's Civic Improvement Clubhouse
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 59 Winburn Way
gers_id: b537fb82-edd6-4492-a5b8-3d3d3f5cd18a
status: finished
publishable: true
held_reason: null
lon: -122.71670645454546
lat: 42.19592520909091
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000513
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
source_script: pipeline/manual/89000513.py
model_file: models/oregon/jackson/models-by-gers/b537fb82-edd6-4492-a5b8-3d3d3f5cd18a.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71670645454546
  lat: 42.19592520909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000007d0f4d8fdcad5ec0e92b4833161945409972744be1ad5ec071adf6b017194540a40689a3e1ad5ec049f201261519454034c40ce8e0ad5ec03d8cfff114194540275b6e7ae1ad5ec015bd9d8e1119454095206d2dddad5ec08d3bef1010194540bf43f6e6dcad5ec0624040081219454059a9fb5bddad5ec0096b0833121945402ab2310addad5ec01f8df96f1419454065129ac9dcad5ec07f95325f141945407d0f4d8fdcad5ec0e92b483316194540
  bbox:
  - -122.7168969
  - 42.1958028
  - -122.7165869
  - 42.1960355
  index_anchor_offset_m: 4.33
---

# 89000513 — Women's Civic Improvement Clubhouse

59 Winburn Way, Ashland, Jackson County, Oregon.

Status **finished**. GERS `b537fb82-edd6-4492-a5b8-3d3d3f5cd18a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000513.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**89000513 — Women's Civic Improvement Clubhouse, Ashland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st frame Craftsman clubhouse 74.5x61.5ft incl 29.8x14ft east porch, wood-shingle walls, hipped shingle roof N-S ridge + 3 intersecting front gables, east gable dormer 3 windows, grouped casements, 4 Doric porch columns; photos east front + north side
Model: eave 3.8 m, total 6.4 m, floors 1, roof hip, front azimuth 90, GERS b537fb82-edd6-4492-a5b8-3d3d3f5cd18a, footprint area 462 m2, queue height 5.108864784240723, queue floors 2, score 78.0. Bespoke features: pediment_front(b,FRONT,EAVE,EAVE+1.7,width_frac=0.8,depth=0.7); porch_front(b,FRONT,0.95,3.2,3.1,4); dormers_front(b,FRONT,1,EAVE,TOTAL)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: front gable/porch read too weak on east face; enlarged pediment gable + porch depth, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/89000513.py; models/oregon/by-gers/b537fb82-edd6-4492-a5b8-3d3d3f5cd18a/model.gltf + metadata.json; render1, render2, 89000513-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/89000513-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/89000513-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: east porch was shallower than the stated 29ft10in x 14ft covered porch and grouped casements read as single windows; deepened the porch to 4.3m and widened the openings, with a stone foundation band.

Regenerated from bespoke `pipeline/manual/89000513.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
