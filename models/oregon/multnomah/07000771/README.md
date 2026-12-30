---
nrhp_ref: '07000771'
nrhp_refs_all:
- '07000771'
name: Yeon, John, Speculative House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3922 N. Lombard St.
gers_id: 75427ce4-70f4-4849-a550-824e3584b9c6
status: finished
publishable: true
held_reason: null
lon: -122.7075055
lat: 45.576946488888886
eave_height_m: 3.1
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000771.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000771.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000771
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
source_script: pipeline/manual/07000771.py
model_file: models/oregon/multnomah/models-by-gers/75427ce4-70f4-4849-a550-824e3584b9c6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7075055
  lat: 45.576946488888886
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001c73e83e4aad5ec0eb7827fad7c9464005e165e146ad5ec003bbf5f5d7c946403b81fae046ad5ec01a3f43eed8c94640bfaa69cd45ad5ec0857f6cedd8c946405f8b27cc45ad5ec019f1530bdbc94640ffdb76eb46ad5ec0aeb02a0cdbc94640ca3be2eb46ad5ec0a292df47dac94640f2f33a3d4aad5ec08a50114cdac946401c73e83e4aad5ec0eb7827fad7c94640
  bbox:
  - -122.7076566
  - 45.5769031
  - -122.7073851
  - 45.5769973
  index_anchor_offset_m: 1.41
---

# 07000771 — Yeon, John, Speculative House

3922 N. Lombard St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `75427ce4-70f4-4849-a550-824e3584b9c6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000771.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**07000771 — Yeon, John, Speculative House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st Northwest Regional plywood house, rectangular+garage L footprint, hip asphalt roof wide eaves, continuous window bands with louvers below glass, 16ft 8-pane living-room bank to courtyard, plywood panel cladding/fence, attached garage east; photos courtyard, fence/garage, window bands
Model: eave 3.1 m, total 5.2 m, floors 1, roof hip, front azimuth 180, GERS 75427ce4-70f4-4849-a550-824e3584b9c6, footprint area 163 m2, queue height 5.0, queue floors 1, score 77.9. Bespoke features: band(b,2.85,3.15,'trim',0.2); bay_front(b,FRONT,1,EAVE,side=0.42,size=5.2); porch_front(b,FRONT,0.3,1.6,2.8,2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: courtyard window bank too small; enlarged bank, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/07000771.py; models/oregon/by-gers/75427ce4-70f4-4849-a550-824e3584b9c6/model.gltf + metadata.json; render1, render2, 07000771-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/07000771-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/07000771-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: hip roof was too steep/tall for the low Northwest Regional house in the photo; lowered the ridge from 5.2m to 4.6m over the 3.1m eave.

Regenerated from bespoke `pipeline/manual/07000771.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
