---
nrhp_ref: 02000949
nrhp_refs_all:
- 02000949
name: Brown, Charles and Martha, House
state: oregon
county: Marion
county_slug: marion
city: Stayton
address: 425 N. First Ave.
gers_id: f95e6994-d980-4163-b568-f8db4d3bb687
status: finished
publishable: true
held_reason: null
lon: -122.79469251176472
lat: 44.798150135294115
eave_height_m: 6.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000949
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
source_script: pipeline/manual/02000949.py
model_file: models/oregon/marion/models-by-gers/f95e6994-d980-4163-b568-f8db4d3bb687.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.79469251176472
  lat: 44.798150135294115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000c4fd9133deb25ec07fe9a3422b664640417b9a38deb25ec0981d3dd928664640479a2e7addb25ec0441fe2d52866464006d9b27cddb25ec08742ba8e2766464048ba0b39dbb25ec08d47a98427664640d2e5cde1dab25ec074eb353d28664640495ee7f0dab25ec0b636e8a628664640b49e10f0dab25ec015c957022966464096e425a4dab25ec0eb49aa0029664640a2050da2dab25ec0d94e4af729664640e322ade7dab25ec06e0e21f82966464025e428e5dab25ec0cc86eb072b66464030babc39dcb25ec07383a10e2b6646409bfae538dcb25ec0fc94be6b2b66464018169282ddb25ec00dd29d712b664640e275fd82ddb25ec0c0aa1f402b664640c4fd9133deb25ec07fe9a3422b664640
  bbox:
  - -122.7948133
  - 44.798081
  - -122.7945943
  - 44.7982008
  index_anchor_offset_m: 1.34
---

# 02000949 — Brown, Charles and Martha, House

425 N. First Ave., Stayton, Marion County, Oregon.

Status **finished**. GERS `f95e6994-d980-4163-b568-f8db4d3bb687`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02000949.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**02000949 — Brown, Charles and Martha, House, Stayton**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st wood Queen Anne/Foursquare, wrap porch turned posts around corner bay, intersecting hips, ornamental gabled dormers patterned shingles, drop siding; photo front/corner
Model: eave 6.6 m, total 9.6 m, floors 2, roof hip, front azimuth 90, GERS f95e6994-d980-4163-b568-f8db4d3bb687, footprint area 187 m2, queue height 6.232443809509277, queue floors None, score 78.7. Bespoke features: porch_front(b,FRONT,0.95,2.0,3.3,6); bay_front(b,FRONT,2,EAVE,0.8,2.8); dormers_front(b,FRONT,3,EAVE,TOTAL); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer; porch_front(b,FRONT,0.95 -> porch_front(b,FRONT,1.6. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/02000949.py; models/oregon/by-gers/f95e6994-d980-4163-b568-f8db4d3bb687/model.gltf + metadata.json; render1, render2, 02000949-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: wrap porch widened/deepened around corner bay per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
