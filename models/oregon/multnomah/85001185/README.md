---
nrhp_ref: '85001185'
nrhp_refs_all:
- '85001185'
name: Portland Police Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 209 SW Oak St.
gers_id: 8fd27f9e-1bb5-4ff3-a6d3-0eff29105187
status: finished
publishable: true
held_reason: null
lon: -122.67329254
lat: 45.520907019999996
eave_height_m: 21.0
total_height_m: 22.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001185.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001185.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001185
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
source_script: pipeline/manual/85001185.py
model_file: models/oregon/multnomah/models-by-gers/8fd27f9e-1bb5-4ff3-a6d3-0eff29105187.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67329254
  lat: 45.520907019999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004ef454e215ab5ec0ce339b6ca8c246409ddf8b8a13ab5ec0346a1904b1c2464011887c3c19ab5ec07a241411b4c24640c29c45941bab5ec013ee9579abc246404ef454e215ab5ec0ce339b6ca8c24640
  bbox:
  - -122.6735583
  - 45.5207649
  - -122.6730677
  - 45.5211202
  index_anchor_offset_m: 4.24
---

# 85001185 — Portland Police Block

209 SW Oak St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8fd27f9e-1bb5-4ff3-a6d3-0eff29105187`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001185.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**85001185 — Portland Police Block, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 5st Police Block 95x100ft steel/concrete brick+limestone, south monumental entry rusticated base, 3st shaft arched windows quoins cornice; historic+later photos
Model: eave 21.0 m, total 22.6 m, floors 5, roof flat, front azimuth 180, GERS 8fd27f9e-1bb5-4ff3-a6d3-0eff29105187, footprint area 906 m2, queue height 29.2, queue floors 5, score 78.3. Bespoke features: band(b,0,4.2,'stone',0.14); columns_front(b,FRONT,4,5.2,1.8,0.36); crests(b,FRONT,EAVE,8); band(b,16.5,17.1,'trim',0.16)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/85001185.py; models/oregon/by-gers/8fd27f9e-1bb5-4ff3-a6d3-0eff29105187/model.gltf + metadata.json; render1, render2, 85001185-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: monumental entry columns enlarged + cornice band per photo/Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
