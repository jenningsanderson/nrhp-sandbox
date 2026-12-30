---
nrhp_ref: '91000144'
nrhp_refs_all:
- '91000144'
name: Ayer, W. B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 811 NW. Nineteenth Ave.
gers_id: 607531cd-0627-47f1-9a25-eb9772d1973f
status: finished
publishable: true
held_reason: null
lon: -122.69098170000001
lat: 45.52873335333333
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000144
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
source_script: pipeline/manual/91000144.py
model_file: models/oregon/multnomah/models-by-gers/607531cd-0627-47f1-9a25-eb9772d1973f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69098170000001
  lat: 45.52873335333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000a8ca524637ac5ec081d31632b2c34640f327e08d3bac5ec08dafe2f9b1c34640caa8328c3bac5ec06f0c01c0b1c34640d69b07663bac5ec0432a7b01acc34640941c0b653cac5ec08af0e5f4abc3464034e6bf513cac5ec05ca6cb07a9c3464007712f7a38ac5ec03e8d203aa9c346402bebed8538ac5ec0082c6ffdaac346409085e81038ac5ec0ae282504abc346408a55833037ac5ec03de30c0fabc34640792fad3c37ac5ec07efa74e1acc3464084c3c19437ac5ec0017d6cdcacc34640d2bc2da237ac5ec047f5e7ecaec3464055b5ee3037ac5ec05932c7f2aec34640a8ca524637ac5ec081d31632b2c34640
  bbox:
  - -122.6911862
  - 45.5285959
  - -122.6908685
  - 45.5288756
  index_anchor_offset_m: 2.61
---

# 91000144 — Ayer, W. B., House

811 NW. Nineteenth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `607531cd-0627-47f1-9a25-eb9772d1973f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000144.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**91000144 — Ayer, W. B., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Jacobethan brick, ~62x100ft stated (footprint 604m2 incl side/rear additions), steep parapeted gables cast-stone coping, symmetrical east front twin end gables + central parapeted dormers, 8/8 sash, 5 tall diagonal brick chimneys, flat-roof side wings; photos east/south/north/entry
Model: eave 7.2 m, total 10.6 m, floors 2, roof gable-front, front azimuth 90, GERS 607531cd-0627-47f1-9a25-eb9772d1973f, footprint area 604 m2, queue height 8.9, queue floors 2, score 77.9. Bespoke features: pediment_front(b,FRONT,EAVE,TOTAL-0.2,width_frac=0.42,depth=0.8); dormers_front(b,FRONT,2,EAVE,TOTAL); columns_front(b,FRONT,2,3.2,depth=1.0,width_frac=0.22,r=0.24); band(b,7.0,7.35,'trim',0.16)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: twin/central parapeted gables and tall chimneys under-read; 3 dormers, larger central gable, chimneys raised. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/91000144.py; models/oregon/by-gers/607531cd-0627-47f1-9a25-eb9772d1973f/model.gltf + metadata.json; render1, render2, 91000144-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/91000144-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/91000144-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: symmetrical east front has twin parapeted end gables flanking the central dormer; render2 showed only the central pediment. Added projecting end bays under the twin gables.

Regenerated from bespoke `pipeline/manual/91000144.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
