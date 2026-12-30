---
nrhp_ref: 01000831
nrhp_refs_all:
- 01000831
name: Nelson, Otto W. and Ida L., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 203 SE 15th Ave.
gers_id: d727fbda-5b65-4b43-b003-6a1842ac868d
status: finished
publishable: true
held_reason: null
lon: -122.65084322
lat: 45.52131612
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000831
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
source_script: pipeline/manual/01000831.py
model_file: models/oregon/multnomah/models-by-gers/d727fbda-5b65-4b43-b003-6a1842ac868d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65084322
  lat: 45.52131612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000db5d5617a6a95ec071f3d775b9c246404cba771ea6a95ec0f3b116fabbc246400f379666a9a95ec0acebab06bcc24640683ae05fa9a95ec02a2d6d82b9c24640db5d5617a6a95ec071f3d775b9c24640
  bbox:
  - -122.6509644
  - 45.5212848
  - -122.6507624
  - 45.5213631
  index_anchor_offset_m: 1.79
---

# 01000831 — Nelson, Otto W. and Ida L., House

203 SE 15th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d727fbda-5b65-4b43-b003-6a1842ac868d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000831.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**01000831 — Nelson, Otto W. and Ida L., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Queen Anne 50x28ft hip volume cross gables dominant east front gable, partial wrap shed porch, cutaway bays, weatherboard+imbricated shingle; photo east
Model: eave 5.2 m, total 8.8 m, floors 1, roof gableF, front azimuth 90, GERS d727fbda-5b65-4b43-b003-6a1842ac868d, footprint area 133 m2, queue height 9.8, queue floors 2, score 78.0. Bespoke features: porch_front(b,FRONT,0.85,2.0,3.1,5); bay_front(b,FRONT,1,EAVE,0.72,2.7); chimneys(b,1,TOTAL)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/01000831.py; models/oregon/by-gers/d727fbda-5b65-4b43-b003-6a1842ac868d/model.gltf + metadata.json; render1, render2, 01000831-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: dominant east front-gable pediment + wrap porch deepened per photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
