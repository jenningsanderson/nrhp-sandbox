---
nrhp_ref: '87000310'
nrhp_refs_all:
- '87000310'
name: Pipes, Martin Luther, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2675 S.W. Vista Ave.
gers_id: fecfeef3-1e1b-41db-9e7b-b6aeb734b557
status: finished
publishable: true
held_reason: null
lon: -122.70424367692308
lat: 45.5062393
eave_height_m: 5.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000310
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
source_script: pipeline/manual/87000310.py
model_file: models/oregon/multnomah/models-by-gers/fecfeef3-1e1b-41db-9e7b-b6aeb734b557.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70424367692308
  lat: 45.5062393
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000ce6cfc2e11ad5ec06e0c4b4dccc04640ebf8d45611ad5ec032923d42cdc046402770462811ad5ec0fc08b254cdc0464074c5d67d11ad5ec08414973ecfc04640cc63288213ad5ec03d68d196cec04640cc07043a13ad5ec01af44afeccc046408a9f104b14ad5ec0f71d68aaccc0464019e7cafb13ad5ec01b423ae1cac0464037bb5a9313ad5ec0e0b3bffdcac046401a2f826b13ad5ec0b0eda309cac046402d1911d610ad5ec0c23ef0e7cac046403f9b0b1211ad5ec068075c57ccc04640ce6cfc2e11ad5ec06e0c4b4dccc04640
  bbox:
  - -122.7043636
  - 45.5061657
  - -122.7041526
  - 45.5063246
  index_anchor_offset_m: 1.97
---

# 87000310 — Pipes, Martin Luther, House

2675 S.W. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `fecfeef3-1e1b-41db-9e7b-b6aeb734b557`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000310.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**87000310 — Pipes, Martin Luther, House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st English Cottage rough stucco steep bellcast gables weatherboard gable ends, east central gable recessed entry cross beams, T-plan living wing west bay; photo entrance/front
Model: eave 5.0 m, total 8.8 m, floors 1, roof gableF, front azimuth 90, GERS fecfeef3-1e1b-41db-9e7b-b6aeb734b557, footprint area 187 m2, queue height 5.6, queue floors 2, score 78.0. Bespoke features: porch_front(b,FRONT,0.45,1.9,3.0,3); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; dormers_front(b,FRONT,2 -> dormers_front(b,FRONT,1. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/87000310.py; models/oregon/by-gers/fecfeef3-1e1b-41db-9e7b-b6aeb734b557/model.gltf + metadata.json; render1, render2, 87000310-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: east central-gable pediment + entry porch deepened per photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
