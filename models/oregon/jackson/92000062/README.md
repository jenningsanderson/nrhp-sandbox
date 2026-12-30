---
nrhp_ref: '92000062'
nrhp_refs_all:
- '92000062'
name: Peil, Emil and Alice Applegate, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 52 Granite St.
gers_id: bea80fc7-3ca2-4287-82f0-da103fe973f7
status: finished
publishable: true
held_reason: null
lon: -122.71702578571428
lat: 42.19644627142857
eave_height_m: 3.9
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000062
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
source_script: pipeline/manual/92000062.py
model_file: models/oregon/jackson/models-by-gers/bea80fc7-3ca2-4287-82f0-da103fe973f7.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71702578571428
  lat: 42.19644627142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000700000074db74bae2ad5ec0bfafdbb1221945406ff02a10e2ad5ec03ad9bc60261945405c51ef4ee3ad5ec004da67df26194540df01f96de3ad5ec0692f473426194540a23c98b9e5ad5ec00a3b7b1d27194540efd64345e6ad5ec029bcba192419454074db74bae2ad5ec0bfafdbb122194540
  bbox:
  - -122.7171796
  - 42.1963713
  - -122.7169228
  - 42.1965062
  index_anchor_offset_m: 2.17
---

# 92000062 — Peil, Emil and Alice Applegate, House

52 Granite St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `bea80fc7-3ca2-4287-82f0-da103fe973f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000062.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**92000062 — Peil, Emil and Alice Applegate, House, Ashland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st Craftsman bungalow wood frame, gable-on-hip roof transverse NE sunroom/garage gable, full-width front porch under main roof massive cut sandstone porch/piers, stippled stucco below watertable, scrolled eave brackets, full basement; photos front porch, front elevation truss gable, side, rear sunroom
Model: eave 3.9 m, total 6.9 m, floors 1, roof hip, front azimuth 270, GERS bea80fc7-3ca2-4287-82f0-da103fe973f7, footprint area 211 m2, queue height 5.3207197189331055, queue floors None, score 77.4. Bespoke features: porch_front(b,FRONT,0.97,3.0,3.3,5); columns_front(b,FRONT,3,3.3,depth=2.7,width_frac=0.75,r=0.42); pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.6,depth=1.2); band(b,0,1.2,'stone',0.08)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: full-width sandstone porch invisible at scale; deepened porch/piers, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/92000062.py; models/oregon/by-gers/bea80fc7-3ca2-4287-82f0-da103fe973f7/model.gltf + metadata.json; render1, render2, 92000062-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/92000062-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/92000062-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: massive cut-sandstone porch piers rendered near-invisible in trim white; enlarged the piers and deepened the front truss gable over the full-width porch.

Regenerated from bespoke `pipeline/manual/92000062.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
