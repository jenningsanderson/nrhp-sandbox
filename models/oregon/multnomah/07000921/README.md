---
nrhp_ref: 07000921
nrhp_refs_all:
- 07000921
name: Olson, Charles and Fae, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 765 SW Walters Rd.
gers_id: 38d7318b-63df-437c-a1ff-481f005931f4
status: finished
publishable: true
held_reason: null
lon: -122.43370493333333
lat: 45.49154208
eave_height_m: 5.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000921.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000921.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000921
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
source_script: pipeline/manual/07000921.py
model_file: models/oregon/multnomah/models-by-gers/38d7318b-63df-437c-a1ff-481f005931f4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.43370493333333
  lat: 45.49154208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f00000079f6a633c19b5ec0b6bf0ef7ecbe46406d8d08c6c19b5ec0f1a375afeebe46405f01f15fc59b5ec0281fcc37ecbe46403c009821c49b5ec047e8c2a3e8be46406121ce1ec39b5ec0ca501553e9be4640a2276552c39b5ec0a089b0e1e9be464049415cdec19b5ec0764c82dceabe4640df03cf18c19b5ec0c465cba8e8be4640c1d31a39c19b5ec0e8b17790e8be46400e4350dac09b5ec0d1ff1774e7be4640982c9386bf9b5ec0dc4b755ce8be46406258b4efc09b5ec099c00875ecbe4640745078bfc09b5ec099ee1a99ecbe4640ebf6a3f2c09b5ec0c82a0021edbe464079f6a633c19b5ec0b6bf0ef7ecbe4640
  bbox:
  - -122.4339218
  - 45.4914384
  - -122.4335648
  - 45.4916591
  index_anchor_offset_m: 5.55
---

# 07000921 — Olson, Charles and Fae, House

765 SW Walters Rd., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `38d7318b-63df-437c-a1ff-481f005931f4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000921.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**07000921 — Olson, Charles and Fae, House, Gresham**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: Flat-Roofed Contemporary Modern 1st over daylight basement, 3 levels conforming to slope, strong horizontal roofline 20ft, centre butterfly roof + lower outer roofs, 16ft window, corner windows, elevated porches iron railings, brick/wood, greenhouse addition; photos front, elevated porch side, rear wing
Model: eave 5.6 m, total 6.6 m, floors 2, roof flat, front azimuth 315, GERS 38d7318b-63df-437c-a1ff-481f005931f4, footprint area 315 m2, queue height 6.2, queue floors None, score 77.9. Bespoke features: balconies_front(b,FRONT,2,EAVE,count=2); porch_front(b,FRONT,0.7,2.4,3.4,4); band(b,5.25,5.65,'trim',0.22); bay_front(b,FRONT,1,EAVE,side=0.5,size=5.0)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: window grid too coarse, terrace porch small; refined spacing, widened porch. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/07000921.py; models/oregon/by-gers/38d7318b-63df-437c-a1ff-481f005931f4/model.gltf + metadata.json; render1, render2, 07000921-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/07000921-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/07000921-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: flat slab and regular window grid missed the strong horizontal roofline, 16ft window bank and glass walls; widened openings into glass bands, enlarged the centre window bay and narrowed the entry terrace.

Regenerated from bespoke `pipeline/manual/07000921.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
