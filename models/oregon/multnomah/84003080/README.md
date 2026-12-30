---
nrhp_ref: '84003080'
nrhp_refs_all:
- '84003080'
name: Harmon-Neils House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2642 NW Lovejoy St.
gers_id: 6cecd7c1-859b-46c4-b1a8-430396430946
status: finished
publishable: true
held_reason: null
lon: -122.70524675333333
lat: 45.52928406666667
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003080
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
source_script: pipeline/manual/84003080.py
model_file: models/oregon/multnomah/models-by-gers/6cecd7c1-859b-46c4-b1a8-430396430946.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70524675333333
  lat: 45.52928406666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000f000000add1bc2d22ad5ec0d3b4d5f6c0c34640a1b0d52f22ad5ec0a9bf5e61c1c34640d0a4034823ad5ec0bbfc3d67c1c34640dcc5ea4523ad5ec05032defbc0c34640d619845e24ad5ec091f359f9c0c346405fb8736124ad5ec06ec1525dc0c34640cfe3e60a25ad5ec09840005fc0c3464070c4a40925ad5ec02ec48fd6bdc346401885138722ad5ec02ec48fd6bdc346400c642c8922ad5ec0bd6a0a09bdc3464019d0663021ad5ec06a6caf05bdc3464025f14d2e21ad5ec00a4ad1cabdc34640ba82120b21ad5ec034c97eccbdc346409003650921ad5ec091f359f9c0c34640add1bc2d22ad5ec0d3b4d5f6c0c34640
  bbox:
  - -122.7053859
  - 45.529206
  - -122.7051414
  - 45.5293397
  index_anchor_offset_m: 2.08
---

# 84003080 — Harmon-Neils House

2642 NW Lovejoy St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6cecd7c1-859b-46c4-b1a8-430396430946`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003080.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**84003080 — Harmon-Neils House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st red-brick Craftsman/Colonial Revival (Doyle), modified rectangle 27x56ft E-W (footprint incl south piazza/sleeping porch), slate gabled roof + slate gable ends, shed dormers slate walls, symmetrical north facade central Tuscan-column entry porch flat copper roof, segmental-arch ground openings, concrete belt course, east/west brick chimneys; photos looking SW, entry, south piazza
Model: eave 7.0 m, total 9.8 m, floors 2, roof gable-side, front azimuth 0, GERS 6cecd7c1-859b-46c4-b1a8-430396430946, footprint area 221 m2, queue height 8.9, queue floors 3, score 77.9. Bespoke features: columns_front(b,FRONT,2,3.6,depth=1.9,width_frac=0.3,r=0.34); dormers_front(b,FRONT,1,EAVE,TOTAL); band(b,3.35,3.6,'trim',0.12); balconies_front(b,FRONT,2,EAVE,count=1)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: Tuscan entry porch too shallow/hidden; deepened/widened columns, raised end chimneys. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/84003080.py; models/oregon/by-gers/6cecd7c1-859b-46c4-b1a8-430396430946/model.gltf + metadata.json; render1, render2, 84003080-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/84003080-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/84003080-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: Tuscan entry columns floated detached from the facade and the long shed dormer read as one small dormer; pulled the portico in to the wall and modelled the dormer's three-window rhythm.

Regenerated from bespoke `pipeline/manual/84003080.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
