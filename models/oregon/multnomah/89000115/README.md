---
nrhp_ref: '89000115'
nrhp_refs_all:
- '89000115'
name: Olympic Cereal Mill
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 107 SE Washington
gers_id: fcfcc145-47e6-4bc3-9327-f53d7f4c84df
status: finished
publishable: true
held_reason: null
lon: -122.66429456666667
lat: 45.51907331666666
eave_height_m: 7.2
total_height_m: 36.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000115.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000115.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000115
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
source_script: pipeline/manual/89000115.py
model_file: models/oregon/multnomah/models-by-gers/fcfcc145-47e6-4bc3-9327-f53d7f4c84df.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66429456666667
  lat: 45.51907331666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000003d693c6c7daa5ec0f2f7414c78c24640c54f88258aaa5ec069705b5b78c2464042cd902a8aaa5ec026e2adf36fc24640540a70308aaa5ec0e311818f66c24640cc2324777daa5ec06c99678066c246403d693c6c7daa5ec0f2f7414c78c24640
  bbox:
  - -122.6646844
  - 45.5187531
  - -122.6639052
  - 45.519298
  index_anchor_offset_m: 19.36
---

# 89000115 — Olympic Cereal Mill

107 SE Washington, Portland, Multnomah County, Oregon.

Status **finished**. GERS `fcfcc145-47e6-4bc3-9327-f53d7f4c84df`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000115.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**89000115 — Olympic Cereal Mill, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Reinforced-concrete cereal mill whole block, southern 2/3 two stories, northern side rises 7 floors, flat roof full parapet, grouped 4/4+6/6 sash, recessed bays/pilasters floors3-7, tower 118ft, SE entry; photos east/west + south/east elevations showing stepped massing
Model: eave 7.2 m, total 36.0 m, floors 2, roof flat, front azimuth 180, GERS fcfcc145-47e6-4bc3-9327-f53d7f4c84df, footprint area 3660 m2, queue height 6.9, queue floors None, score 77.9. Bespoke features: b.box('wall',0,14.5,0,24.5,59,20.5); b.box('wall',17,17,24.5,36.0,15,13); b.box('trim',0,14.5,24.5,25.1,59.6,21.1); [b.box('glass',29.6,yy,zz,zz+1.7,0.18,2.2) for zz in (10.5,14.0,17.5,21.0) for yy in (8,13,18,23)]; [b.box('glass',xx,24.9,zz,zz+1.7,2.4,0.18) for zz in (10.5,14.0,17.5,21.0) for xx in (-22,-14,-6,2,10)]; awning_front(b,FRONT,3.6,0.85,2.2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: stepped 2st/7st/tower massing correct but tower blank; added tower sash rows, deeper loading canopy. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/89000115.py; models/oregon/by-gers/fcfcc145-47e6-4bc3-9327-f53d7f4c84df/model.gltf + metadata.json; render1, render2, 89000115-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/89000115-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/89000115-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: northern seven-floor block was blank on its long south face (Section 7: recessed bays/pilasters with sash above the windowless 3rd/4th floors); added sash rows to that face and the tower's west face.

Regenerated from bespoke `pipeline/manual/89000115.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
