---
nrhp_ref: '91000139'
nrhp_refs_all:
- '91000139'
name: Sheffield, John and Sarah, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4272 SE. Washington St.
gers_id: 341ffba5-fbb3-40be-88da-7f3e0b41aa4e
status: finished
publishable: true
held_reason: null
lon: -122.61802963636364
lat: 45.51836473636364
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000139.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000139.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000139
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
source_script: pipeline/manual/91000139.py
model_file: models/oregon/multnomah/models-by-gers/341ffba5-fbb3-40be-88da-7f3e0b41aa4e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.61802963636364
  lat: 45.51836473636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000076c075c58ca75ec0d141f2295bc2464017a133c48ca75ec01e0714a05cc24640c3e1bb838ea75ec071056fa35cc2464016e016878ea75ec097491e9958c246409340de0690a75ec05688a29b58c24640f25f200890a75ec0803b9a3457c24640cabed0c88ca75ec06efeba2e57c246406b9f8ec78ca75ec0d90a9a9658c24640ac2f5c678da75ec06dca709758c24640b85043658da75ec06601c92a5bc2464076c075c58ca75ec0d141f2295bc24640
  bbox:
  - -122.618166
  - 45.5182856
  - -122.6179667
  - 45.5184521
  index_anchor_offset_m: 0.86
---

# 91000139 — Sheffield, John and Sarah, House

4272 SE. Washington St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `341ffba5-fbb3-40be-88da-7f3e0b41aa4e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000139.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**91000139 — Sheffield, John and Sarah, House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2st Paradise Springs farmhouse two gables larger 16x31ft N-S + smaller 12x16ft E-W set back north, 1st rear additions c1900 lean-to porch, heavy timber balloon frame cedar shingle roof, plain tall sash, north elevation to Washington St, east gable end; photos north, north/east, west, east, south
Model: eave 6.2 m, total 8.8 m, floors 2, roof gable-front, front azimuth 0, GERS 341ffba5-fbb3-40be-88da-7f3e0b41aa4e, footprint area 162 m2, queue height 7.1, queue floors 1, score 77.5. Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.55,depth=0.7); porch_front(b,FRONT,0.45,1.8,2.9,3)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: entry porch cue too small; widened porch, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/91000139.py; models/oregon/by-gers/341ffba5-fbb3-40be-88da-7f3e0b41aa4e/model.gltf + metadata.json; render1, render2, 91000139-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/91000139-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/91000139-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: lean-to entry porch was too shallow against the north gable elevation; deepened it, two-gable massing retained.

Regenerated from bespoke `pipeline/manual/91000139.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
