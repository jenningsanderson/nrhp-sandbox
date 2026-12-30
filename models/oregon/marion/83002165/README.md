---
nrhp_ref: '83002165'
nrhp_refs_all:
- '83002165'
name: South First National Bank Block
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 241-247 Commercial St., NE
gers_id: d4e809bb-85c1-40f2-91f8-59ce07273ca8
status: finished
publishable: true
held_reason: null
lon: -123.04005581999999
lat: 44.9420887
eave_height_m: 7.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002165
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
source_script: pipeline/manual/83002165.py
model_file: models/oregon/marion/models-by-gers/d4e809bb-85c1-40f2-91f8-59ce07273ca8.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04005581999999
  lat: 44.9420887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000050000001da386808dc25ec044801d4993784640a0fa07918cc25ec00ca36a059778464096ee096d94c25ec075eb90f69a78464031f54e6095c25ec0e884d041977846401da386808dc25ec044801d4993784640
  bbox:
  - -123.0403672
  - 44.9419948
  - -123.0398295
  - 44.9422291
  index_anchor_offset_m: 4.26
---

# 83002165 — South First National Bank Block

241-247 Commercial St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `d4e809bb-85c1-40f2-91f8-59ce07273ca8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002165.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**83002165 — South First National Bank Block, Salem**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st High Victorian Italianate brick/stucco double unit main 44x80ft +60ft 1st rear warehouse addition, east Commercial St facade cast-iron/galvanized columns bracketed cornice pent roof, upper stucco 2 sections 3 bays rusticated pilasters tall 1/1 sash string courses, plate-glass shopfronts recessed entry; photos east front, historic block, aerial, west warehouse
Model: eave 7.8 m, total 8.6 m, floors 2, roof flat, front azimuth 70, GERS d4e809bb-85c1-40f2-91f8-59ce07273ca8, footprint area 539 m2, queue height None, queue floors None, score 77.5. Bespoke features: band(b,3.9,4.2,'trim',0.16); band(b,7.3,7.8,'trim',0.24); crests(b,FRONT,EAVE,count=6); awning_front(b,FRONT,3.6,0.92,1.6)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: uniform 2st volume overstates 1st rear warehouse and long side read as front; rebuilt stepped 2st east main + 1st rear, front edge corrected to east short facade. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/83002165.py; models/oregon/by-gers/d4e809bb-85c1-40f2-91f8-59ce07273ca8/model.gltf + metadata.json; render1, render2, 83002165-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/83002165-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/83002165-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: stepped main-block box was misplaced/yawed, rendering as a huge blank slab beside the facade; re-seated the 44x80ft two-storey block on the front (Commercial St) portion of the footprint, aligned to the front edge, over the one-storey rear addition.

Regenerated from bespoke `pipeline/manual/83002165.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
