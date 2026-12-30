---
nrhp_ref: '82001507'
nrhp_refs_all:
- '82001507'
name: Pickel, Dr. E. B., Rental House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 815 W. Main St.
gers_id: 218bc21e-b412-46e5-8396-6e1f21a363c9
status: finished
publishable: true
held_reason: null
lon: -122.88119760000001
lat: 42.32352389230769
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001507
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
source_script: pipeline/manual/82001507.py
model_file: models/oregon/jackson/models-by-gers/218bc21e-b412-46e5-8396-6e1f21a363c9.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.88119760000001
  lat: 42.32352389230769
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000009738f24064b85ec05a70f55267294540f657344264b85ec07c4ed5986b294540c718b38064b85ec07c4ed5986b29454085b35bcb64b85ec0e78efe976b294540cc457c2766b85ec052cf27976b29454001e6102766b85ec0dc8a581f6a2945403786a52666b85ec08830d9d3692945406c263a2666b85ec00c152d8a68294540baeef7d566b85ec07755568968294540ef8e8cd566b85ec09c3171506729454067dc2ffa65b85ec030f14751672945400d7dc1b865b85ec030f14751672945409738f24064b85ec05a70f55267294540
  bbox:
  - -122.8812766
  - 42.3234654
  - -122.881119
  - 42.3235961
  index_anchor_offset_m: 1.71
---

# 82001507 — Pickel, Dr. E. B., Rental House

815 W. Main St., Medford, Jackson County, Oregon.

Status **finished**. GERS `218bc21e-b412-46e5-8396-6e1f21a363c9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82001507.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**82001507 — Pickel, Dr. E. B., Rental House, Medford**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st L-plan wood Pickel rental, north principal steep gable, wrap hip porch north/west, rear ell, brick cold-store west; photo north
Model: eave 6.4 m, total 9.4 m, floors 2, roof gable, front azimuth 0, GERS 218bc21e-b412-46e5-8396-6e1f21a363c9, footprint area 152 m2, queue height 5.216259479522705, queue floors None, score 78.1. Bespoke features: porch_front(b,FRONT,0.88,2.0,3.2,5); dormers_front(b,FRONT,1,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; axis=EDGE_DIR) -> axis=NORM). Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/82001507.py; models/oregon/by-gers/218bc21e-b412-46e5-8396-6e1f21a363c9/model.gltf + metadata.json; render1, render2, 82001507-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: wrap hip porch deepened + north gable pediment per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
