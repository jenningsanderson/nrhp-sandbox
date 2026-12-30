---
nrhp_ref: '81000521'
nrhp_refs_all:
- '81000521'
name: Wells, George A., Jr., House
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 10635 Buena Vista Rd.
gers_id: 6a039e47-1c6b-473a-a1e0-d61a45e56251
status: held
publishable: false
held_reason: HELD footprint 233m2/26.4x12.8m (87x42ft) vs 29x58ft (156m2) ground plan in Section 7; polygon
  merges detached well-house/adjacent mass, needs rematch/split
lon: -123.1525189
lat: 44.7797951
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000521.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000521.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000521
quality:
  verdict: held
  held_reason: HELD footprint 233m2/26.4x12.8m (87x42ft) vs 29x58ft (156m2) ground plan in Section 7;
    polygon merges detached well-house/adjacent mass, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: null
  judge_summary: 'Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted
    by reviewer.'
sculpt: sculpt.py
source_script: pipeline/manual/81000521.py
model_file: models/oregon/polk/models-by-gers/6a039e47-1c6b-473a-a1e0-d61a45e56251.gltf
index: models/oregon/polk/index.yaml
---

# 81000521 — Wells, George A., Jr., House

10635 Buena Vista Rd., Independence, Polk County, Oregon.

Status **held** — held: HELD footprint 233m2/26.4x12.8m (87x42ft) vs 29x58ft (156m2) ground plan in Section 7; polygon merges detached well-house/adjacent mass, needs rematch/split. GERS `6a039e47-1c6b-473a-a1e0-d61a45e56251`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000521.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

Review verdicts: Verdict: Publishable | Verdict: Held after independent review. Demoted by reviewer.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000521 — Wells, George A., Jr., House, Independence**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Queen Anne farmhouse T-plan 29x58ft +1.5st rear wing, gold body white trim shiplap, cross-axial gables pedimented ends, polygonal north wing, Eastlake veranda east+north turned posts spindle cornice/jigsaw railing, 1/1 elongated sash, central brick stove chimney flared top, asbestos shingle roof; photos east front, north wing, veranda
Model: eave 6.8 m, total 10.0 m, floors 2, roof gable-front, front azimuth 90, GERS 6a039e47-1c6b-473a-a1e0-d61a45e56251, footprint area 233 m2, queue height 4.449817180633545, queue floors None, score 77.6. Bespoke features: porch_front(b,FRONT,0.9,2.7,3.3,6); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.58,depth=0.8); bay_front(b,FRONT,2,EAVE,side=0.24,size=3.4)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: Eastlake veranda too shallow; deepened veranda, raised central chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/81000521.py; models/oregon/by-gers/6a039e47-1c6b-473a-a1e0-d61a45e56251/model.gltf + metadata.json; render1, render2, 81000521-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held after independent review. Demoted by reviewer.

Re-read Section 7 from `conflation/oregon/cache/81000521-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/81000521-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: DEMOTED to held: Section 7 ground plan is 29x58ft (156m2) T-plan plus veranda/rear wing, but the footprint is 233m2 spanning 26.4x12.8m (87x42ft), merging the detached well-house/adjacent mass; render2 is an elongated two-storey bar. Needs rematch/split.

Regenerated from bespoke `pipeline/manual/81000521.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
