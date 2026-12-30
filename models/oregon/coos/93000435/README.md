---
nrhp_ref: '93000435'
nrhp_refs_all:
- '93000435'
name: Nerdrum, Hjalte, House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 955 S. Fifth St.
gers_id: 2711258e-7a9a-48c2-b2a7-3e586b6b8595
status: finished
publishable: true
held_reason: null
lon: -124.21789576
lat: 43.358861860000005
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000435.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000435.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000435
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
source_script: pipeline/manual/93000435.py
model_file: models/oregon/coos/models-by-gers/2711258e-7a9a-48c2-b2a7-3e586b6b8595.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21789576
  lat: 43.358861860000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c6d6d8caf00d5fc0ba84436ff1ad4540b97b6fc2f30d5fc0f03be180f1ad4540c5b35fd2f30d5fc01053c7cfebad4540d20ec9daf00d5fc0db9b29beebad4540c6d6d8caf00d5fc0ba84436ff1ad4540
  bbox:
  - -124.2180067
  - 43.3587568
  - -124.2178218
  - 43.3589326
  index_anchor_offset_m: 2.42
---

# 93000435 — Nerdrum, Hjalte, House

955 S. Fifth St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `2711258e-7a9a-48c2-b2a7-3e586b6b8595`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000435.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**93000435 — Nerdrum, Hjalte, House, Coos Bay**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Colonial Revival stucco composition hip roof deep overhangs, 2 east hip dormers + west shed dormer, central east entrance porch balustrade quartet Tuscan columns, 6/2 double-hung larger main windows, stucco basement; photos east front, porch, north/south, dormers
Model: eave 7.0 m, total 9.8 m, floors 2, roof hip, front azimuth 90, GERS 2711258e-7a9a-48c2-b2a7-3e586b6b8595, footprint area 283 m2, queue height 6.101978302001953, queue floors None, score 77.6. Bespoke features: columns_front(b,FRONT,4,3.8,depth=2.4,width_frac=0.42,r=0.34); balconies_front(b,FRONT,2,EAVE,count=1); dormers_front(b,FRONT,2,EAVE,TOTAL); band(b,6.65,7.0,'trim',0.2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: Tuscan portico slab-like, chimney buried; deepened columns, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/93000435.py; models/oregon/by-gers/2711258e-7a9a-48c2-b2a7-3e586b6b8595/model.gltf + metadata.json; render1, render2, 93000435-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/93000435-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/93000435-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: central entrance porch with balustrade over the quartet of Tuscan columns was missing (columns + slab only); added the porch deck/balustrade tier at the column line.

Regenerated from bespoke `pipeline/manual/93000435.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
