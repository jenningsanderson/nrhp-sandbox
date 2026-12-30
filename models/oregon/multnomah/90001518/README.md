---
nrhp_ref: '90001518'
nrhp_refs_all:
- '90001518'
name: Wheeler, James E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2417 SW 16th Ave.
gers_id: 523ff2c4-751d-48bc-ad92-4376fd3ab95f
status: finished
publishable: true
held_reason: null
lon: -122.6956409
lat: 45.508728053333336
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001518.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001518.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001518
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
source_script: pipeline/manual/90001518.py
model_file: models/oregon/multnomah/models-by-gers/523ff2c4-751d-48bc-ad92-4376fd3ab95f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6956409
  lat: 45.508728053333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000e624ef7783ac5ec080d82d5d1cc146400b74379982ac5ec03da9e5bd20c146403965c97784ac5ec0fb57fbe021c1464075c295fd84ac5ec07366bb421fc14640a44396bb85ac5ec002abd9b91fc14640fdb90d0f86ac5ec0020d36751ec146402cb1d76086ac5ec0d388997d1ec1464050429f7e86ac5ec0e50d30f31dc146407a1d71c886ac5ec0d90352071ec1464097d75b1487ac5ec0b01413e51cc1464086f93c9086ac5ec0f1796a9a1cc14640fd71569f86ac5ec0b05cca541cc146409e865e3585ac5ec0ceeb3eb61bc14640c87bd5ca84ac5ec080ec9a351dc14640e624ef7783ac5ec080d82d5d1cc14640
  bbox:
  - -122.6957446
  - 45.5086582
  - -122.6954711
  - 45.5088464
  index_anchor_offset_m: 5.29
---

# 90001518 — Wheeler, James E., House

2417 SW 16th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `523ff2c4-751d-48bc-ad92-4376fd3ab95f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001518.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**90001518 — Wheeler, James E., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Colonial Revival weatherboard rectangular + south rear wing, side gable dormers (3 east round-arch), east formal facade central Doric portico pediment fanlight, Palladian stair window, pedimented gable ends, dentil entablature, north side porch full length, 2 chimneys; photos east front, north porch/gable, west/south
Model: eave 6.8 m, total 9.6 m, floors 2, roof gable-side, front azimuth 90, GERS 523ff2c4-751d-48bc-ad92-4376fd3ab95f, footprint area 228 m2, queue height 5.879735946655273, queue floors 1, score 77.8. Bespoke features: columns_front(b,FRONT,2,3.6,depth=1.9,width_frac=0.26,r=0.32); pediment_front(b,FRONT,3.6,4.7,width_frac=0.3,depth=1.9); dormers_front(b,FRONT,3,EAVE,TOTAL); band(b,6.45,6.8,'trim',0.16)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: side-gable roof notched over irregular footprint, portico hidden; roof rebuilt on principal axis, portico enlarged, chimneys raised. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/90001518.py; models/oregon/by-gers/523ff2c4-751d-48bc-ad92-4376fd3ab95f/model.gltf + metadata.json; render1, render2, 90001518-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/90001518-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/90001518-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: Section 7/photo: side-facing gable roof with gable dormers; render2 substituted a hip mass. Rebuilt as the documented side gable, dormers/portico retained.

Regenerated from bespoke `pipeline/manual/90001518.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
