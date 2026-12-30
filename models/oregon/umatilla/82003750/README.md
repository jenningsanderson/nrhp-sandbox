---
nrhp_ref: '82003750'
nrhp_refs_all:
- '82003750'
name: Hendricks Building (K.O.T.M.)
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 369 S. Main St.
gers_id: 540f2a55-dac5-443a-bb02-e6072b532b0a
status: finished
publishable: true
held_reason: null
lon: -118.78659522000001
lat: 45.6706473
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003750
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
source_script: pipeline/manual/82003750.py
model_file: models/oregon/umatilla/models-by-gers/540f2a55-dac5-443a-bb02-e6072b532b0a.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78659522000001
  lat: 45.6706473
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004cd2eb0555b25dc0d9695a18d8d5464051eb47d455b25dc0fb1f60addad5464042e32e675bb25dc0aad15048d7d546409ce9149a5ab25dc01cdb21b4d4d546404cd2eb0555b25dc0d9695a18d8d54640
  bbox:
  - -118.7868288
  - 45.6705537
  - -118.7864394
  - 45.670736
  index_anchor_offset_m: 3.04
---

# 82003750 — Hendricks Building (K.O.T.M.)

369 S. Main St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `540f2a55-dac5-443a-bb02-e6072b532b0a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003750.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**82003750 — Hendricks Building (K.O.T.M.), Pendleton**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st High Victorian Italianate brick 32.5x100ft long axis E-W east shopfronts Main St, segmental-arch 2nd windows architrave/belt, strip pilasters double bays, corbeled cornice parapet recessed panels 7 flues, cast-iron storefront columns corner entry, built-up flat roof, light brown paint off-white trim; photos east front, south side, detail
Model: eave 7.6 m, total 8.4 m, floors 2, roof flat, front azimuth 90, GERS 540f2a55-dac5-443a-bb02-e6072b532b0a, footprint area 277 m2, queue height None, queue floors None, score 77.6. Bespoke features: band(b,3.8,4.1,'trim',0.16); band(b,7.15,7.6,'trim',0.22); crests(b,FRONT,EAVE,count=4); awning_front(b,FRONT,3.4,0.92,1.5)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: storefront awning/parapet ornaments under-read; deeper awning, more crests. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/82003750.py; models/oregon/by-gers/540f2a55-dac5-443a-bb02-e6072b532b0a/model.gltf + metadata.json; render1, render2, 82003750-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/82003750-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/82003750-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: Section 7 counts seven intact corbeled flues on the parapet; render2 had six crests and an oversize awning. Set seven flue crests and reduced the awning.

Regenerated from bespoke `pipeline/manual/82003750.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
