---
nrhp_ref: 01001068
nrhp_refs_all:
- 01001068
name: Costello, James C. and Mary A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2043 NE Tillamook
gers_id: 46074345-551d-4911-b1f9-d6b23abe6b2d
status: finished
publishable: true
held_reason: null
lon: -122.64469730769231
lat: 45.53767399230769
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001068
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded
    (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/01001068.py
model_file: models/oregon/multnomah/models-by-gers/46074345-551d-4911-b1f9-d6b23abe6b2d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64469730769231
  lat: 45.53767399230769
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000002b508bc143a95ec07ccfedcad3c4464048dc63e943a95ec0e70f17cad3c44640601e32e543a95ec09665e31cd0c44640cceec9c342a95ec054a4671fd0c44640372ff3c242a95ec01f6393a1cfc44640e43334f941a95ec048e240a3cfc4464079f30afa41a95ec042c3ac61d0c44640a91e1fe340a95ec001023164d0c44640bb5bfee840a95ec004dbd2b4d5c446403defc68242a95ec0b0dc77b1d5c44640decf848142a95ec081165cbdd4c44640c00f62c243a95ec02e1801bad4c446402b508bc143a95ec07ccfedcad3c44640
  bbox:
  - -122.64477
  - 45.5375864
  - -122.6445854
  - 45.5377718
  index_anchor_offset_m: 2.06
---

# 01001068 — Costello, James C. and Mary A., House

2043 NE Tillamook, Portland, Multnomah County, Oregon.

Status **finished**. GERS `46074345-551d-4911-b1f9-d6b23abe6b2d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- /
- s
- u
- b
- s
- t
- i
- t
- u
- t
- e
- ;
-  
- c
- o
- m
- p
- l
- e
- x
- /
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
- i
- n
-  
- e
- v
- i
- d
- e
- n
- c
- e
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

Review verdicts: Verdict: Publishable | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01001068 — Costello, James C. and Mary A., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Arts&Crafts rough stone+stucco cross gables multiple dormers, gable ends E/W, south gables over bay/tripartite; photo front
Model: eave 7.4 m, total 11.0 m, floors 3, roof gable, front azimuth 180, GERS 46074345-551d-4911-b1f9-d6b23abe6b2d, footprint area 248 m2, queue height 11.5, queue floors 3, score 78.5. Bespoke features: porch_front(b,FRONT,0.45,1.9,3.2,3); bay_front(b,FRONT,2,EAVE,0.3,2.8); dormers_front(b,FRONT,3,EAVE,TOTAL); chimneys(b,2,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; FLOORS=3 -> FLOORS=2. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/01001068.py; models/oregon/by-gers/46074345-551d-4911-b1f9-d6b23abe6b2d/model.gltf + metadata.json; render1, render2, 01001068-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: rough-stone base band + cross-gable pediment per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
