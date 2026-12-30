---
nrhp_ref: '80003358'
nrhp_refs_all:
- '80003358'
name: Buckler-Henry House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2324 SE Ivon St.
gers_id: 1b205872-4ecd-4519-916c-a131f8934c93
status: finished
publishable: true
held_reason: null
lon: -122.64195104000001
lat: 45.503917859999994
eave_height_m: 6.9
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003358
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
source_script: pipeline/manual/80003358.py
model_file: models/oregon/multnomah/models-by-gers/1b205872-4ecd-4519-916c-a131f8934c93.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64195104000001
  lat: 45.503917859999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003ce2ebc616a95ec0b7d49c1782c046408fe046ca16a95ec0543541d47dc04640f6b1272614a95ec06c770fd07dc04640a2b3cc2214a95ec0cf166b1382c046403ce2ebc616a95ec0b7d49c1782c04640
  bbox:
  - -122.642016
  - 45.5038395
  - -122.641854
  - 45.5039701
  index_anchor_offset_m: 1.91
---

# 80003358 — Buckler-Henry House

2324 SE Ivon St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1b205872-4ecd-4519-916c-a131f8934c93`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003358.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**80003358 — Buckler-Henry House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st+attic red-brick Queen Anne/Eastlake, 33x44ft widest, irregular cross plan (footprint rectangle fills notches - caveat), steep mixed roof central A-roof ridge 13ft above attic floor +5 gables/hips, front slanted bay, east square bays, NW 2nd-floor balcony over entry, front porch tapered columns, 3 chimneys; photos NW/SE corners, east bay, balcony (front obscured by trees)
Model: eave 6.9 m, total 10.8 m, floors 2, roof gable-principal, front azimuth 0, GERS 1b205872-4ecd-4519-916c-a131f8934c93, footprint area 182 m2, queue height 11.0, queue floors 2, score 77.9. Bespoke features: bay_front(b,FRONT,2,EAVE,side=0.68,size=3.0); porch_front(b,FRONT,0.4,1.9,3.4,3); balconies_front(b,FRONT,2,EAVE,count=1); dormers_front(b,FRONT,2,EAVE,TOTAL); band(b,0,0.7,'stone',0.12)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: roof not steep enough, front bay/porch small; steepened total, enlarged bay+porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/80003358.py; models/oregon/by-gers/1b205872-4ecd-4519-916c-a131f8934c93/model.gltf + metadata.json; render1, render2, 80003358-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/80003358-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/80003358-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: steep mixed roof with central A-roof and multiple small gables read as a plain gable over a rectangle; added a front cross-gable pediment, a third dormer and the second front bay.

Regenerated from bespoke `pipeline/manual/80003358.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
