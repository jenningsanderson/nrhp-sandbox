---
nrhp_ref: '92001315'
nrhp_refs_all:
- '92001315'
name: Harlocker, Judge Lintner, House
state: oregon
county: Coos
county_slug: coos
city: Coquille
address: 18 S. Collier St.
gers_id: ecafbbac-7f32-40e2-bb7a-ccfdb57d0c71
status: finished
publishable: true
held_reason: null
lon: -124.1856014875
lat: 43.1735718375
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001315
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
source_script: pipeline/manual/92001315.py
model_file: models/oregon/coos/models-by-gers/ecafbbac-7f32-40e2-bb7a-ccfdb57d0c71.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.1856014875
  lat: 43.1735718375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000010000000ed79a3fbde0b5fc0131c4de438964540160a229ce00b5fc0131c4de438964540cf5ac0bae00b5fc0fbd97ee838964540e0979fc0e00b5fc037b0b03b38964540ab251de5e00b5fc0fbf3233438964540a5373701e10b5fc00183499638964540161e8f74e10b5fc03007e68d38964540c2644fa7e10b5fc07e48090b38964540b6155685e10b5fc090fbb1a4379645402d776682e10b5fc043d43373379645402dea93dce10b5fc02b9265773796454075c707e2e10b5fc00e09298936964540635c16b8e10b5fc03d8dc580369645407bb5edc5e10b5fc02799e66734964540ed79a3fbde0b5fc00f57186c34964540ed79a3fbde0b5fc0131c4de438964540
  bbox:
  - -124.1856618
  - 43.1734743
  - -124.1854848
  - 43.1736117
  index_anchor_offset_m: 3.1
---

# 92001315 — Harlocker, Judge Lintner, House

18 S. Collier St., Coquille, Coos County, Oregon.

Status **finished**. GERS `ecafbbac-7f32-40e2-bb7a-ccfdb57d0c71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001315.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**92001315 — Harlocker, Judge Lintner, House, Coquille**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Queen Anne weatherboard+imbricated shingle, west entry L porch, hexagonal NW tower, steep intersecting gables, ornate gable truss; photo west+gabledetail
Model: eave 7.0 m, total 11.0 m, floors 2, roof gable, front azimuth 270, GERS ecafbbac-7f32-40e2-bb7a-ccfdb57d0c71, footprint area 200 m2, queue height 5.55237340927124, queue floors 3, score 78.8. Bespoke features: porch_front(b,FRONT,0.5,1.9,3.2,4); tower_corner(b,FRONT,1,3.0,9.6,3.0,octagon=True); dormers_front(b,FRONT,2,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; tower_corner(b,FRONT,1,3.0,9.6,3.0 -> tower_corner(b,FRONT,1,3.0,10.2,3.0. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/92001315.py; models/oregon/by-gers/ecafbbac-7f32-40e2-bb7a-ccfdb57d0c71/model.gltf + metadata.json; render1, render2, 92001315-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: hexagonal NW tower raised to ridge height + gable pediment per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
