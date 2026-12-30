---
nrhp_ref: '87000334'
nrhp_refs_all:
- '87000334'
name: Carter-Goodrich House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 521 Church St.
gers_id: 79b05433-276b-4368-ad6e-26e171b818c2
status: held
publishable: false
held_reason: Latest Overture footprint 79b05433 316m2/23.7x25.1m vs house+garage 64x30ft (178m2 max) merges
  porch/garage/adjacent mass, historic lobe not delineated; footprint-fit 2/5, held pending split/rematch.
lon: -123.079912
lat: 45.221101
eave_height_m: 3.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000334.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000334.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000334
quality:
  verdict: held
  held_reason: Latest Overture footprint 79b05433 316m2/23.7x25.1m vs house+garage 64x30ft (178m2 max)
    merges porch/garage/adjacent mass, historic lobe not delineated; footprint-fit 2/5, held pending split/rematch.
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Held — HELD footprint 316m2/24x25m vs house+garage 64x30ft
    (178m2 max); polygon merges porch/garage/adjacent mass or is wrong, needs rematch/split | Verdict:
    Held after independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/87000334.py
model_file: models/oregon/yamhill/models-by-gers/79b05433-276b-4368-ad6e-26e171b818c2.gltf
index: models/oregon/yamhill/index.yaml
---

# 87000334 — Carter-Goodrich House

521 Church St., Dayton, Yamhill County, Oregon.

Status **held** — held: Latest Overture footprint 79b05433 316m2/23.7x25.1m vs house+garage 64x30ft (178m2 max) merges porch/garage/adjacent mass, historic lobe not delineated; footprint-fit 2/5, held pending split/rematch.. GERS `79b05433-276b-4368-ad6e-26e171b818c2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000334.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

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

Review verdicts: Verdict: Held — HELD footprint 316m2/24x25m vs house+garage 64x30ft (178m2 max); polygon merges porch/garage/adjacent mass or is wrong, needs rematch/split | Verdict: Held after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000334 — Carter-Goodrich House, Dayton**

Verdict: Held — HELD footprint 316m2/24x25m vs house+garage 64x30ft (178m2 max); polygon merges porch/garage/adjacent mass or is wrong, needs rematch/split
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st+attic Bungalow rectangular shiplap, gable roof brackets wide eaves shed dormers, 1/1 sash grouped, leaded front window, wraparound porch fluted metal columns, rear garage addition, house+garage 64x30ft; photo front + site plan
Model: eave 3.6 m, total 6.8 m, floors 1, roof gable-front, front azimuth 45, GERS 79b05433-276b-4368-ad6e-26e171b818c2, footprint area 316 m2, queue height 4.467629909515381, queue floors None, score 77.8. Bespoke features: porch_front(b,FRONT,0.95,2.6,3.0,6); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.6,depth=0.7); dormers_front(b,FRONT,1,EAVE,TOTAL)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo (held footprint): wraparound porch too shallow; deepened porch, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/87000334.py; models/oregon/by-gers/79b05433-276b-4368-ad6e-26e171b818c2/model.gltf + metadata.json; render1, render2, 87000334-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review.

Re-read Section 7 from `conflation/oregon/cache/87000334-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/87000334-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: HELD confirmed: 316m2/24x25m footprint vs house+garage 64x30ft (178m2 max) in Section 7, and the render is an elongated merged mass unlike the compact bungalow photo. Shed dormers modelled as the plural in the text; still held for rematch/split.

Regenerated from bespoke `pipeline/manual/87000334.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
