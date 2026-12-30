---
nrhp_ref: '97000140'
nrhp_refs_all:
- '97000140'
name: Johnston, Andrew J. and Anna B., Farmstead
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 18025 S. Harding Rd.
gers_id: df8e4a35-8717-482b-ba15-910a553b56a8
status: finished
publishable: true
held_reason: null
lon: -122.42306344615385
lat: 45.344932223076924
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000140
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
source_script: pipeline/manual/97000140.py
model_file: models/oregon/clackamas/models-by-gers/df8e4a35-8717-482b-ba15-910a553b56a8.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.42306344615385
  lat: 45.344932223076924
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000ce55f31c119b5ec016736b2d27ac46400f176f1a119b5ec01bfc581c29ac4640499c1551139b5ec02c39382229ac4640a9bb5752139b5ec0daf85d2228ac46409cd95317159b5ec05776662728ac4640c6580119159b5ec0f8fd9b1727ac4640bf677ffb159b5ec0b63c201a27ac4640a725b1ff159b5ec08363e0ca23ac464055021885139b5ec0dc662ac423ac4640f6e2d583139b5ec04617e5e324ac4640c7a6f0fb129b5ec01d9837e224ac46403e0801f9129b5ec0fe309d3127ac4640ce55f31c119b5ec016736b2d27ac4640
  bbox:
  - -122.4232177
  - 45.3448415
  - -122.4229189
  - 45.3450053
  index_anchor_offset_m: 5.45
---

# 97000140 — Johnston, Andrew J. and Anna B., Farmstead

18025 S. Harding Rd., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `df8e4a35-8717-482b-ba15-910a553b56a8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000140.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**97000140 — Johnston, Andrew J. and Anna B., Farmstead, Oregon City**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Farmstead house: 2st vernacular Queen Anne cross-gabled rectangle 36x43ft shiplap, south front, 2st polygonal SW tower domical spire filigreed finial, Eastlake spindle gable/veranda, tall 1/1 sash, kitchen ell +16x32 woodshed NE (barn/shed/garage separate, not in packet), cedar shingle roof; photos south view tower, south bay, east kitchen porch
Model: eave 6.6 m, total 10.2 m, floors 2, roof gable-front, front azimuth 180, GERS df8e4a35-8717-482b-ba15-910a553b56a8, footprint area 252 m2, queue height 9.2, queue floors None, score 77.5. Bespoke features: tower_corner(b,FRONT,side=-1,size=3.8,h=8.6,roof_h=3.4,octagon=True); porch_front(b,FRONT,0.7,2.5,3.3,4); bay_front(b,FRONT,2,EAVE,side=0.68,size=3.2); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.8)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: south veranda too shallow; deepened veranda, raised chimney (tower/spire retained). Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/97000140.py; models/oregon/by-gers/df8e4a35-8717-482b-ba15-910a553b56a8/model.gltf + metadata.json; render1, render2, 97000140-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/97000140-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/97000140-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: two-storey polygonal SW tower with domical spire is the dominant feature; render2 tower was squat. Raised the tower and spire, veranda/bay retained.

Regenerated from bespoke `pipeline/manual/97000140.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
