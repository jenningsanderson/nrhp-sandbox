---
nrhp_ref: '79002123'
nrhp_refs_all:
- '79002123'
name: Witzel, Robert, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 6576 Joseph St., SE
gers_id: 5948062d-8462-42ef-a104-d4d9d71cf5a1
status: finished
publishable: true
held_reason: null
lon: -122.9272094
lat: 44.8848962
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002123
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
source_script: pipeline/manual/79002123.py
model_file: models/oregon/marion/models-by-gers/5948062d-8462-42ef-a104-d4d9d71cf5a1.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.9272094
  lat: 44.8848962
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a4fd0fb056bb5ec09c6a2dcc427146401b48179b56bb5ec0239eec6646714640971b0c7558bb5ec09411178046714640088f368e58bb5ec00dde57e542714640a4fd0fb056bb5ec09c6a2dcc42714640
  bbox:
  - -122.92728
  - 44.884851
  - -122.927161
  - 44.884964
  index_anchor_offset_m: 1.52
---

# 79002123 — Witzel, Robert, House

6576 Joseph St., SE, Salem, Marion County, Oregon.

Status **finished**. GERS `5948062d-8462-42ef-a104-d4d9d71cf5a1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002123.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**79002123 — Witzel, Robert, House, Salem**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st frame farmhouse rectangular shiplap, double piazza across north front (east ground enclosed kitchen), upper porch roof under gable eaves turned balusters chamfered posts Tuscan capitals, rear lean-tos shingled upper rear, tall narrow 1/1 sash, stone foundation, end chimneys; photos north front historic+1979, west/south lean-to
Model: eave 6.2 m, total 8.8 m, floors 2, roof gable-side, front azimuth 0, GERS 5948062d-8462-42ef-a104-d4d9d71cf5a1, footprint area 110 m2, queue height 3.5776422023773193, queue floors None, score 77.8. Bespoke features: porch_front(b,FRONT,0.97,2.5,3.1,5); balconies_front(b,FRONT,2,EAVE,count=1); band(b,0,0.55,'stone',0.12)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: double piazza ground level too shallow; deepened porch, raised end chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/79002123.py; models/oregon/by-gers/5948062d-8462-42ef-a104-d4d9d71cf5a1/model.gltf + metadata.json; render1, render2, 79002123-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/79002123-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/79002123-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: Section 7: double piazza across the north front; render2 had only the ground porch. Added the upper piazza tier under the gable eaves.

Regenerated from bespoke `pipeline/manual/79002123.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
