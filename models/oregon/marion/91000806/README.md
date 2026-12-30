---
nrhp_ref: '91000806'
nrhp_refs_all:
- '91000806'
name: Lamport, Frederick S., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 590 Lower Ben Lomond Dr. SE.
gers_id: 8d85147f-b28b-42e1-bb57-eb55180228fb
status: finished
publishable: true
held_reason: null
lon: -123.04066719999999
lat: 44.91694606666667
eave_height_m: 6.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000806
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
source_script: pipeline/manual/91000806.py
model_file: models/oregon/marion/models-by-gers/8d85147f-b28b-42e1-bb57-eb55180228fb.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04066719999999
  lat: 44.91694606666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000c78157cb9dc25ec0944be3175e7546405ce509849dc25ec0cbf44bc45b754640758f6cae9ac25ec0e31c75745c754640041c42959ac25ec02afd84b35b75464029266f8099c25ec0addba0f65b754640224f92ae99c25ec0be1248895d75464066dafe9595c25ec02995f0845e754640a1f2afe595c25ec0a54e401361754640c460fe0a99c25ec01cb3ec49607546406458c51b99c25ec093e34ee96075464052b9895a9ac25ec04089cf9d60754640c90391459ac25ec02861a6ed5f754640bc3b32569bc25ec0a5828aaa5f754640630ad6389bc25ec00b7c45b75e754640c78157cb9dc25ec0944be3175e754640
  bbox:
  - -123.040881
  - 44.916861
  - -123.04038
  - 44.917025
  index_anchor_offset_m: 2.94
---

# 91000806 — Lamport, Frederick S., House

590 Lower Ben Lomond Dr. SE., Salem, Marion County, Oregon.

Status **finished**. GERS `8d85147f-b28b-42e1-bb57-eb55180228fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000806.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**91000806 — Lamport, Frederick S., House, Salem**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st English Cottage asymmetrical multi-gable wood shingle, half-timber/bay, hip dormers, 3 chimneys, integrated garage west; photo gateway/front
Model: eave 6.6 m, total 10.6 m, floors 2, roof gable, front azimuth 180, GERS 8d85147f-b28b-42e1-bb57-eb55180228fb, footprint area 377 m2, queue height 6.943459987640381, queue floors None, score 78.0. Bespoke features: bay_front(b,FRONT,2,EAVE,0.6,3.0); dormers_front(b,FRONT,3,EAVE,TOTAL); porch_front(b,FRONT,0.4,1.9,3.2,3); chimneys(b,3,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; TOTAL=10.0 -> TOTAL=10.6. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/91000806.py; models/oregon/by-gers/8d85147f-b28b-42e1-bb57-eb55180228fb/model.gltf + metadata.json; render1, render2, 91000806-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: multi-gable pediment + extra hip dormer per Sec7 (elongated telescoping wings). Regenerated bespoke script (no procedural generator), render3 saved: render3.
