---
nrhp_ref: '89000092'
nrhp_refs_all:
- '89000092'
name: Fisher, Thaddeus, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 913--15 SE 33rd
gers_id: 5c005562-ddde-4b1b-a385-19a8fea11ec8
status: finished
publishable: true
held_reason: null
lon: -122.63129385714286
lat: 45.51615854285715
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000092.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000092.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000092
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
source_script: pipeline/manual/89000092.py
model_file: models/oregon/multnomah/models-by-gers/5c005562-ddde-4b1b-a385-19a8fea11ec8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.63129385714286
  lat: 45.51615854285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000036c2ecaf68a85ec0e69a5d5210c246408a8164f066a85ec0275cd94f10c24640f5c18def66a85ec0b0253f3d11c24640025f76f464a85ec0f1e6ba3a11c24640d8dfc8f264a85ec00809ac7713c24640778368ad68a85ec01a468b7d13c2464036c2ecaf68a85ec0e69a5d5210c24640
  bbox:
  - -122.6313896
  - 45.5161228
  - -122.6311614
  - 45.5162198
  index_anchor_offset_m: 3.27
---

# 89000092 — Fisher, Thaddeus, House

913--15 SE 33rd, Portland, Multnomah County, Oregon.

Status **finished**. GERS `5c005562-ddde-4b1b-a385-19a8fea11ec8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000092.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**89000092 — Fisher, Thaddeus, House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Queen Anne asymmetrical weatherboard brick foundation, intersecting cross gables patterned shingles, NE 3st rectangular tower bellcast pyramidal roof finial oval window, SE wraparound porch turned columns fan brackets, 2nd porch over east entry hip+pediment spindlework, fishscale/imbricated shingle bands, 3 chimneys; photos NE tower, east elevation
Model: eave 7.0 m, total 10.8 m, floors 2, roof gable-front, front azimuth 90, GERS 5c005562-ddde-4b1b-a385-19a8fea11ec8, footprint area 161 m2, queue height 11.6, queue floors 3, score 77.4. Bespoke features: tower_corner(b,FRONT,side=1,size=3.4,h=10.2,roof_h=3.2); porch_front(b,FRONT,0.8,2.7,3.4,5); balconies_front(b,FRONT,2,EAVE,count=1); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.8); band(b,3.3,3.9,'accent',0.08)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: NE tower/wraparound porch too flush; enlarged tower+porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/89000092.py; models/oregon/by-gers/5c005562-ddde-4b1b-a385-19a8fea11ec8/model.gltf + metadata.json; render1, render2, 89000092-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/89000092-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/89000092-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: fishscale band cut across the middle of the facade and the NE three-storey tower under-read; moved the patterned-shingle band to the gable level and enlarged the tower.

Regenerated from bespoke `pipeline/manual/89000092.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
