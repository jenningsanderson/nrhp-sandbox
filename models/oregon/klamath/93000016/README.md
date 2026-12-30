---
nrhp_ref: '93000016'
nrhp_refs_all:
- '93000016'
name: Mills, Warren, House
state: oregon
county: Klamath
county_slug: klamath
city: Klamath Falls
address: 123 High St.
gers_id: 710d2ff8-0aaf-4523-83ea-1fe9e57d8ea6
status: finished
publishable: true
held_reason: null
lon: -121.7879811
lat: 42.2228694
eave_height_m: 4.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000016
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
source_script: pipeline/manual/93000016.py
model_file: models/oregon/klamath/models-by-gers/710d2ff8-0aaf-4523-83ea-1fe9e57d8ea6.gltf
index: models/oregon/klamath/index.yaml
anchor:
  lon: -121.7879811
  lat: 42.2228694
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a4d81bc66e725ec019b03fe4881c4540504a52e36f725ec0cd7a8c4d861c45409e35898b6d725ec04513831b841c4540f2c3526e6c725ec062c499ba861c4540a4d81bc66e725ec019b03fe4881c4540
  bbox:
  - -121.7880791
  - 42.2227816
  - -121.7878681
  - 42.2229276
  index_anchor_offset_m: 1.7
---

# 93000016 — Mills, Warren, House

123 High St., Klamath Falls, Klamath County, Oregon.

Status **finished**. GERS `710d2ff8-0aaf-4523-83ea-1fe9e57d8ea6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000016.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**93000016 — Mills, Warren, House, Klamath Falls**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1.5st Eastlake cottage wood frame daylight basement, gable/hip roofs, SE asymmetrical facade centred entry recessed between slanted bay and screened porch, turned porch columns, imbricated/fishscale gable shingles sunburst frieze basketweave, hooded bracketed square east bay; photos front SE, bay detail, east side
Model: eave 4.8 m, total 8.4 m, floors 2, roof gable-front, front azimuth 135, GERS 710d2ff8-0aaf-4523-83ea-1fe9e57d8ea6, footprint area 146 m2, queue height 5.338195323944092, queue floors None, score 77.4. Bespoke features: bay_front(b,FRONT,2,EAVE,side=-0.35,size=3.6); porch_front(b,FRONT,0.55,2.5,3.3,4); pediment_front(b,FRONT,EAVE,TOTAL-0.1,width_frac=0.55,depth=0.9); band(b,4.35,4.8,'accent',0.1)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: slanted bay detached from facade, porch shallow, chimney buried; repositioned bay onto facade, deepened porch, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/93000016.py; models/oregon/by-gers/710d2ff8-0aaf-4523-83ea-1fe9e57d8ea6/model.gltf + metadata.json; render1, render2, 93000016-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/93000016-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/93000016-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: openings modelled two full floors on a 1.5-storey cottage over a daylight basement, doubling the facade rows; set one opening floor, slanted bay/screened porch retained.

Regenerated from bespoke `pipeline/manual/93000016.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
