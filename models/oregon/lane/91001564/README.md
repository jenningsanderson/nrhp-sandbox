---
nrhp_ref: '91001564'
nrhp_refs_all:
- '91001564'
name: Alpha Phi Sorority House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1050 Hilyard St.
gers_id: c9d07887-e743-4804-a032-1187e3683a02
status: finished
publishable: true
held_reason: null
lon: -123.08239573076922
lat: 44.04815404615385
eave_height_m: 7.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001564.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001564.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001564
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
source_script: pipeline/manual/91001564.py
model_file: models/oregon/lane/models-by-gers/c9d07887-e743-4804-a032-1187e3683a02.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08239573076922
  lat: 44.04815404615385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000001e5a1aae44c55ec05977e2282f0646400bf7257648c55ec00c7e761b2f064640701b576d48c55ec068db1fde2906464047fe052747c55ec0e55828e329064640d6a1e41f47c55ec04c3041b22506464011d19e8147c55ec022b193b0250646409453967c47c55ec04e3cb1982206464001b7387444c55ec04837c2a2220646404eb0a48144c55ec00ebe30992a064640d7f26f3c44c55ec0a37d079a2a064640f550364044c55ec06cd49eed2c06464001fc53aa44c55ec0d714c8ec2c0646401e5a1aae44c55ec05977e2282f064640
  bbox:
  - -123.0825477
  - 44.0479308
  - -123.0822898
  - 44.0483142
  index_anchor_offset_m: 7.22
---

# 91001564 — Alpha Phi Sorority House

1050 Hilyard St., Eugene, Lane County, Oregon.

Status **finished**. GERS `c9d07887-e743-4804-a032-1187e3683a02`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001564.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**91001564 — Alpha Phi Sorority House, Eugene**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Norman farmhouse L-plan daylight basement, stucco 1st/gable ends wood bevel siding upper flared overhang, steep main gable N-S intersecting gables, east projecting entry gable + larger south gable, multipane casements, 2 interior chimneys, 1957 south addition; photos east front, north, west, south steep gables
Model: eave 7.4 m, total 12.2 m, floors 3, roof gable-principal, front azimuth 90, GERS c9d07887-e743-4804-a032-1187e3683a02, footprint area 686 m2, queue height 7.420253276824951, queue floors None, score 77.4. Bespoke features: band(b,0,3.2,'stone',0.06); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.5,depth=1.1); bay_front(b,FRONT,3,EAVE,side=0.3,size=3.4); dormers_front(b,FRONT,2,EAVE,TOTAL); porch_front(b,FRONT,0.36,1.9,3.2,2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: east entry gable under-read, chimneys buried; enlarged entry gable, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/91001564.py; models/oregon/by-gers/c9d07887-e743-4804-a032-1187e3683a02/model.gltf + metadata.json; render1, render2, 91001564-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/91001564-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/91001564-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: openings modelled three full floors over the whole L (incl. 1957 wing), giving a four-row dormitory bar; Section 7 is 2.5 storeys over a daylight basement. Set two opening floors, reduced the stucco band to the first storey and deepened the projecting east entry gable.

Regenerated from bespoke `pipeline/manual/91001564.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
