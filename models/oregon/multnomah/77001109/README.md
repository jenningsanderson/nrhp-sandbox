---
nrhp_ref: '77001109'
nrhp_refs_all:
- '77001109'
name: Barber Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 532--538 SE Grand Ave.
gers_id: 96dc4d8f-69b4-4686-824c-809ff5798e1e
status: finished
publishable: true
held_reason: null
lon: -122.66040018333332
lat: 45.51883106666667
eave_height_m: 12.4
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001109.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001109.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001109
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
source_script: pipeline/manual/77001109.py
model_file: models/oregon/multnomah/models-by-gers/96dc4d8f-69b4-4686-824c-809ff5798e1e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66040018333332
  lat: 45.51883106666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000f3ffaa2347aa5ec07c0c569c6ac24640f3ffaa2347aa5ec02b20a3f265c24640f7d26fba40aa5ec02b20a3f265c24640f7d26fba40aa5ec07c0c569c6ac24640d3e2e71a41aa5ec07c0c569c6ac24640f3ffaa2347aa5ec07c0c569c6ac24640
  bbox:
  - -122.660592
  - 45.5187362
  - -122.6602007
  - 45.5188785
  index_anchor_offset_m: 2.63
---

# 77001109 — Barber Block

532--538 SE Grand Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `96dc4d8f-69b4-4686-824c-809ff5798e1e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001109.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**77001109 — Barber Block, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 3st Barber Block 50x100ft masonry/stucco, truncated metal hip roof, west Grand Ave facade 3 bays stucco pilasters cornices paneled frieze, projecting bays, central round-arch entry, cast-iron storefronts, upper sash+transoms, roofline console/chimney ornaments; photos west front + west/south
Model: eave 12.4 m, total 14.6 m, floors 3, roof hip, front azimuth 270, GERS 96dc4d8f-69b4-4686-824c-809ff5798e1e, footprint area 483 m2, queue height 18.6, queue floors None, score 77.7. Bespoke features: bay_front(b,FRONT,3,EAVE,side=0.18,size=3.4); bay_front(b,FRONT,3,EAVE,side=0.82,size=3.4); crests(b,FRONT,EAVE,count=5); band(b,4.1,4.45,'trim',0.16); band(b,8.2,8.55,'trim',0.16); band(b,11.9,12.4,'trim',0.22)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: projecting bays/roofline ornaments too small on west facade; enlarged bays, more crests. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/77001109.py; models/oregon/by-gers/96dc4d8f-69b4-4686-824c-809ff5798e1e/model.gltf + metadata.json; render1, render2, 77001109-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/77001109-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/77001109-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: ornate west facade gablets/cresting and projecting bays under-read against the truncated hip; added the central west pediment-gablet, enlarged both projecting bays and densified roofline crests.

Regenerated from bespoke `pipeline/manual/77001109.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
