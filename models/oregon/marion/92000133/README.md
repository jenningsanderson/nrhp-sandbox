---
nrhp_ref: '92000133'
nrhp_refs_all:
- '92000133'
name: Paulus, Christopher, Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 355, 357 and 363 Court St. NE.
gers_id: 22b756f9-32eb-47cf-90a4-254a03b80063
status: finished
publishable: true
held_reason: null
lon: -123.03886045
lat: 44.94153186666667
eave_height_m: 9.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000133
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
source_script: pipeline/manual/92000133.py
model_file: models/oregon/marion/models-by-gers/22b756f9-32eb-47cf-90a4-254a03b80063.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03886045
  lat: 44.94153186666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 010300000001000000060000009c2c5a257dc25ec05b9fcd05897846409bde6a427fc25ec006d4409880784640d8bd70427cc25ec02a5437177f7846401a68e32d7cc25ec01ea67d737f784640a46bcb257ac25ec0ea5fed83877846409c2c5a257dc25ec05b9fcd0589784640
  bbox:
  - -123.0390173
  - 44.9413785
  - -123.0387053
  - 44.9416816
  index_anchor_offset_m: 0.22
---

# 92000133 — Paulus, Christopher, Building

355, 357 and 363 Court St. NE., Salem, Marion County, Oregon.

Status **finished**. GERS `22b756f9-32eb-47cf-90a4-254a03b80063`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000133.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**92000133 — Paulus, Christopher, Building, Salem**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st brick/stucco Commercial 50x85ft 31ft south Court St facade, storefront leaded transoms awning, arched 2nd windows, parapet; historic photos
Model: eave 9.4 m, total 10.2 m, floors 2, roof flat, front azimuth 180, GERS 22b756f9-32eb-47cf-90a4-254a03b80063, footprint area 464 m2, queue height None, queue floors 3, score 78.4. Bespoke features: awning_front(b,FRONT,4.4,0.94,1.7); crests(b,FRONT,EAVE,7); band(b,5.2,5.55,'trim',0.14)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/92000133.py; models/oregon/by-gers/22b756f9-32eb-47cf-90a4-254a03b80063/model.gltf + metadata.json; render1, render2, 92000133-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: parapet band + deeper storefront awning per Court St photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
