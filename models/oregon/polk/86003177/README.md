---
nrhp_ref: '86003177'
nrhp_refs_all:
- '86003177'
name: Wheeler, J. A., House
state: oregon
county: Polk
county_slug: polk
city: Independence
address: 386 Monmouth St.
gers_id: 95651cab-0ac9-4d7d-b2e1-dba7b5c3dee4
status: finished
publishable: true
held_reason: null
lon: -123.18863933076923
lat: 44.851406315384615
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003177.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003177.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003177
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
source_script: pipeline/manual/86003177.py
model_file: models/oregon/polk/models-by-gers/95651cab-0ac9-4d7d-b2e1-dba7b5c3dee4.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.18863933076923
  lat: 44.851406315384615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000067e3d24213cc5ec003b68311fb6c4640842458c114cc5ec0eb73b515fb6c46403742f5c514cc5ec0bd299b28f86c464073a895f812cc5ec0abecbb22f86c4640dee8bef712cc5ec016e52db2f86c464098b2c2e311cc5ec0c2e6d2aef86c46407a54fcdf11cc5ec03268322dfb6c46405798bed710cc5ec0df69d729fb6c464098593ad510cc5ec01f532dd8fc6c4640fd0406ff11cc5ec0735188dbfc6c464032a59afe11cc5ec0619edf41fd6c464014e5773f13cc5ec0495c1146fd6c464067e3d24213cc5ec003b68311fb6c4640
  bbox:
  - -123.1887679
  - 44.8513225
  - -123.1885274
  - 44.8514793
  index_anchor_offset_m: 4.62
---

# 86003177 — Wheeler, J. A., House

386 Monmouth St., Independence, Polk County, Oregon.

Status **finished**. GERS `95651cab-0ac9-4d7d-b2e1-dba7b5c3dee4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86003177.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**86003177 — Wheeler, J. A., House, Independence**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st vernacular/Italianate balloon frame, south front, intersecting gable boxed cornice, 2st polygonal front bay, two corner porches, lap siding; SW tower lost 1962 not modelled; photo south
Model: eave 6.6 m, total 9.4 m, floors 2, roof gable, front azimuth 180, GERS 95651cab-0ac9-4d7d-b2e1-dba7b5c3dee4, footprint area 205 m2, queue height 3.402059555053711, queue floors None, score 78.9. Bespoke features: porch_front(b,FRONT,0.9,1.9,3.2,5); bay_front(b,FRONT,2,EAVE,0.5,3.0); chimneys(b,2,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; pediment_front(b,FRONT,EAVE,TOTAL-0.3,0.35,0.6)  # front gable ornament over polygonal bay. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/86003177.py; models/oregon/by-gers/95651cab-0ac9-4d7d-b2e1-dba7b5c3dee4/model.gltf + metadata.json; render1, render2, 86003177-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: 2st polygonal front bay enlarged + front gable pediment per south photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
