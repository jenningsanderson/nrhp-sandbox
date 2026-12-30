---
nrhp_ref: '90000274'
nrhp_refs_all:
- '90000274'
name: Lewis, William H., Model House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2877 NW. Westover Rd.
gers_id: ebebcc84-c0e0-4f09-85ce-706a7b545dc7
status: finished
publishable: true
held_reason: null
lon: -122.70982612857142
lat: 45.53250457142857
eave_height_m: 7.2
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000274.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000274.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000274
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
source_script: pipeline/manual/90000274.py
model_file: models/oregon/multnomah/models-by-gers/ebebcc84-c0e0-4f09-85ce-706a7b545dc7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70982612857142
  lat: 45.53250457142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000006f8676a96cad5ec08d052a8826c446409f9a81806bad5ec085ac133c2ac44640572767286ead5ec0789cfddc2bc446403e9de1bc6ead5ec0fcc808032ac44640380b20216fad5ec032aeb8382ac44640d9a326b06fad5ec04b9a9a5f28c446406f8676a96cad5ec08d052a8826c44640
  bbox:
  - -122.7099419
  - 45.5324259
  - -122.7096864
  - 45.5325886
  index_anchor_offset_m: 0.79
---

# 90000274 — Lewis, William H., Model House

2877 NW. Westover Rd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ebebcc84-c0e0-4f09-85ce-706a7b545dc7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000274.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**90000274 — Lewis, William H., Model House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Dutch Gambrel Colonial Revival weatherboard daylight basement, gambrel roof shed dormers pedimented wall dormers, segmental-arch front entry sidelights, large covered porch, south enclosed porch lattice, sleeping porches, cornice-head double-hung windows; historic photos hilltop SE elevation, rear porch (exterior distant - form from text+photo)
Model: eave 7.2 m, total 11.2 m, floors 3, roof gambrel, front azimuth 180, GERS ebebcc84-c0e0-4f09-85ce-706a7b545dc7, footprint area 203 m2, queue height 8.3, queue floors 2, score 77.4. Bespoke features: dormers_front(b,FRONT,3,EAVE,TOTAL); porch_front(b,FRONT,0.75,2.6,3.4,5); columns_front(b,FRONT,2,3.5,depth=1.6,width_frac=0.24,r=0.32); balconies_front(b,FRONT,3,EAVE,count=1)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs historic photo/text: covered porch too shallow, chimneys buried; deepened porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/90000274.py; models/oregon/by-gers/ebebcc84-c0e0-4f09-85ce-706a7b545dc7/model.gltf + metadata.json; render1, render2, 90000274-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/90000274-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/90000274-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: Dutch gambrel dormers/large covered porch under-read; deepened the porch and enlarged the segmental-arch entry columns (gambrel approximation remains labelled).

Regenerated from bespoke `pipeline/manual/90000274.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
