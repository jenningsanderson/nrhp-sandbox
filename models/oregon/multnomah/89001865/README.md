---
nrhp_ref: '89001865'
nrhp_refs_all:
- '89001865'
name: Miller, Henry B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2439 NE. 21st St.
gers_id: 25de9797-c86c-4558-9579-324dc1b983f4
status: finished
publishable: true
held_reason: null
lon: -122.64469276
lat: 45.54031596
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001865.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001865.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001865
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
source_script: pipeline/manual/89001865.py
model_file: models/oregon/multnomah/models-by-gers/25de9797-c86c-4558-9579-324dc1b983f4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64469276
  lat: 45.54031596
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005a304c0144a95ec0cc2ac7bf2ac54640a812affc43a95ec08d052a8826c546407422669b40a95ec03402e08e26c54640f19f6ea040a95ec008e753c72ac546405a304c0144a95ec0cc2ac7bf2ac54640
  bbox:
  - -122.6447757
  - 45.5402384
  - -122.6445683
  - 45.540368
  index_anchor_offset_m: 2.15
---

# 89001865 — Miller, Henry B., House

2439 NE. 21st St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `25de9797-c86c-4558-9579-324dc1b983f4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001865.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**89001865 — Miller, Henry B., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Tudor Revival/Arts&Crafts irregular plan (footprint rectangle caveat), white-painted brick 1st floor, half-timbered upper + projecting east gable over 2st bowed bay, multiple composition gables, east portico/terrace, double-gable north dormer, 2 chimneys; photos east front, north, south, west
Model: eave 6.6 m, total 10.4 m, floors 2, roof gable-front, front azimuth 90, GERS 25de9797-c86c-4558-9579-324dc1b983f4, footprint area 230 m2, queue height 11.6, queue floors 3, score 77.9. Bespoke features: band(b,3.3,6.55,'accent',0.05); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.9); bay_front(b,FRONT,2,EAVE,side=0.5,size=3.6); porch_front(b,FRONT,0.36,1.9,3.2,3); dormers_front(b,FRONT,2,EAVE,TOTAL)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: bowed bay/chimneys under-read; enlarged bay, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/89001865.py; models/oregon/by-gers/25de9797-c86c-4558-9579-324dc1b983f4/model.gltf + metadata.json; render1, render2, 89001865-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/89001865-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/89001865-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: half-timbered upper storey rendered as a solid dark-brown band over the whole second floor; reduced it to a gable-level timber band and enlarged the two-storey bowed bay under the projecting gable.

Regenerated from bespoke `pipeline/manual/89001865.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
