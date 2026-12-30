---
nrhp_ref: '78002294'
nrhp_refs_all:
- '78002294'
name: White John B., House
state: oregon
county: Jackson
county_slug: jackson
city: Rock Point
address: 86 N. River Rd.
gers_id: 44e24bc8-3fcc-40a0-aad4-6eeb19864562
status: finished
publishable: true
held_reason: null
lon: -123.09219073846154
lat: 42.43308773076923
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002294.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002294.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002294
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
source_script: pipeline/manual/78002294.py
model_file: models/oregon/jackson/models-by-gers/44e24bc8-3fcc-40a0-aad4-6eeb19864562.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -123.09219073846154
  lat: 42.43308773076923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000003755f7c8e6c55ec0ba9b4c8171374540a1d79fc4e7c55ec0315c1d0071374540245a97bfe7c55ec014e74dea703745407e18c682e7c55ec0d9e841e66f3745408a6a5bdee6c55ec0ce46f8286d3745401f44d72ae6c55ec02dd967846d374540cc176a03e6c55ec0516dcbdb6c374540d2641069e5c55ec0f8c5a52a6d37454085b0bf91e5c55ec00feeceda6d3745404309e9dfe4c55ec0d9c067356e3745401382b0aee5c55ec0498446b071374540435fd5b4e6c55ec043c70e2a713745403755f7c8e6c55ec0ba9b4c8171374540
  bbox:
  - -123.092271
  - 42.4330096
  - -123.0920944
  - 42.433157
  index_anchor_offset_m: 1.8
---

# 78002294 — White John B., House

86 N. River Rd., Rock Point, Jackson County, Oregon.

Status **finished**. GERS `44e24bc8-3fcc-40a0-aad4-6eeb19864562`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002294.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**78002294 — White John B., House, Rock Point**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st L-plan south-facing dressed siding, shingled gable roof rear slope breaks lower, 31ft formal facade 9/6 sash pedimented architraves flanking central entry transom/sidelights, gable entry portico boxed cornice decorative post framework, ell 6/6 sash shed porches, flared-top chimney; photos south facade, west/south ell, north, east
Model: eave 3.6 m, total 6.6 m, floors 1, roof gable-side, front azimuth 180, GERS 44e24bc8-3fcc-40a0-aad4-6eeb19864562, footprint area 147 m2, queue height 4.942058086395264, queue floors None, score 77.5. Bespoke features: pediment_front(b,FRONT,3.2,4.9,width_frac=0.36,depth=2.2); columns_front(b,FRONT,2,3.2,depth=2.0,width_frac=0.28,r=0.24); porch_front(b,FRONT,0.4,2.0,3.0,2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: entry portico tiny, roof too low; steepened roof, enlarged portico pediment, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/78002294.py; models/oregon/by-gers/44e24bc8-3fcc-40a0-aad4-6eeb19864562/model.gltf + metadata.json; render1, render2, 78002294-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/78002294-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/78002294-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: gable entry portico is the facade feature; render2 portico was shallow and the chimney a stub (text: rebuilt flare-top chimney). Deepened the portico pediment and raised the chimney.

Regenerated from bespoke `pipeline/manual/78002294.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
