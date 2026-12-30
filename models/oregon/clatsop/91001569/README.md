---
nrhp_ref: '91001569'
nrhp_refs_all:
- '91001569'
name: Preston, Charles, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Seaside
address: 141 Ave. I
gers_id: b0b39f07-744e-497a-b2e9-cfc9cc9622df
status: finished
publishable: true
held_reason: null
lon: -123.9294506
lat: 45.98850306
eave_height_m: 6.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001569.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001569.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001569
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
source_script: pipeline/manual/91001569.py
model_file: models/oregon/clatsop/models-by-gers/b0b39f07-744e-497a-b2e9-cfc9cc9622df.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.9294506
  lat: 45.98850306
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006d3590d37cfb5ec04f39cbd188fe464096557d537dfb5ec00951bea085fe46407a17940e7bfb5ec086e86bf184fe464050f7a68e7afb5ec03711a22188fe46406d3590d37cfb5ec04f39cbd188fe4640
  bbox:
  - -123.9295243
  - 45.9884321
  - -123.9293553
  - 45.9885504
  index_anchor_offset_m: 1.55
---

# 91001569 — Preston, Charles, House

141 Ave. I, Seaside, Clatsop County, Oregon.

Status **finished**. GERS `b0b39f07-744e-497a-b2e9-cfc9cc9622df`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001569.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**91001569 — Preston, Charles, House, Seaside**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Craftsman/Bungalow modified rectangle, low truncated hip composition roof wide eaves exposed rafters, partially enclosed porch across north facade wrapping east sunporch, 1/1 sash, stuccoed east exterior chimney, detached garage not in footprint; photo facade + garage
Model: eave 6.0 m, total 7.8 m, floors 2, roof hip, front azimuth 0, GERS b0b39f07-744e-497a-b2e9-cfc9cc9622df, footprint area 122 m2, queue height 6.021563529968262, queue floors None, score 77.8. Bespoke features: porch_front(b,FRONT,0.96,2.4,3.1,5); band(b,5.7,6.05,'trim',0.2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: facade porch too shallow, chimney buried; deepened porch, raised stucco chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/91001569.py; models/oregon/by-gers/b0b39f07-744e-497a-b2e9-cfc9cc9622df/model.gltf + metadata.json; render1, render2, 91001569-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/91001569-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/91001569-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: photo shows a tall thin chimney well above the truncated hip; render2 had a stub. Raised the chimney and added the stucco foundation band.

Regenerated from bespoke `pipeline/manual/91001569.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
