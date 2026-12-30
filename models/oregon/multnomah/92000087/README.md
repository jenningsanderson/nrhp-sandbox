---
nrhp_ref: '92000087'
nrhp_refs_all:
- '92000087'
name: Roome--Stearns House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2146 NE. Twelfth Ave.
gers_id: 11046b0f-7563-4aae-9f0f-1f4a4276f5f3
status: finished
publishable: true
held_reason: null
lon: -122.65323483333334
lat: 45.53816935555555
eave_height_m: 3.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000087.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000087.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000087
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
source_script: pipeline/manual/92000087.py
model_file: models/oregon/multnomah/models-by-gers/11046b0f-7563-4aae-9f0f-1f4a4276f5f3.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65323483333334
  lat: 45.53816935555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000000dc7f319d0a95ec01a2e1796e4c44640ada7b118d0a95ec0ab6a381be1c4464067d07586cea95ec03f2a0f1ce1c4464067d07586cea95ec02d019deee1c446402657b1f8cda95ec02d019deee1c44640f0b61cf9cda95ec0aa08dc5fe2c44640fcac8d0ccda95ec03fc8b260e2c44640916c640dcda95ec0d86c9b98e4c446400dc7f319d0a95ec01a2e1796e4c44640
  bbox:
  - -122.6533265
  - 45.5381197
  - -122.6531402
  - 45.5382262
  index_anchor_offset_m: 2.53
---

# 92000087 — Roome--Stearns House

2146 NE. Twelfth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `11046b0f-7563-4aae-9f0f-1f4a4276f5f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000087.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**92000087 — Roome--Stearns House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 1st+attic Queen Anne cottage 59x22ft weatherboard, steep shingled gable, prominent cutaway bays west(front)+south fishscale gables, front porch, tall windows ornate trim, 2 fluted end chimneys at apex, raised bank/daylight basement; photos front/south bays, rear addition
Model: eave 3.8 m, total 8.2 m, floors 1, roof gable-front, front azimuth 270, GERS 11046b0f-7563-4aae-9f0f-1f4a4276f5f3, footprint area 145 m2, queue height 8.1, queue floors 2, score 77.7. Bespoke features: bay_front(b,FRONT,1,EAVE,side=0.62,size=3.4); pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.8); porch_front(b,FRONT,0.55,2.2,3.1,4)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: front bay/porch small, chimneys buried; enlarged bay+porch, raised chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/92000087.py; models/oregon/by-gers/11046b0f-7563-4aae-9f0f-1f4a4276f5f3/model.gltf + metadata.json; render1, render2, 92000087-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/92000087-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/92000087-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: prominent front cutaway bay and porch under-read; enlarged the bay, widened the porch and deepened the fishscale front gable.

Regenerated from bespoke `pipeline/manual/92000087.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
