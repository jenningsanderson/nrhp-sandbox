---
nrhp_ref: '91000146'
nrhp_refs_all:
- '91000146'
name: Johnson, C. D., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2582 NW. Lovejoy St.
gers_id: 53990bc7-69c8-4590-968b-274d13d37d6b
status: finished
publishable: true
held_reason: null
lon: -122.70430396153846
lat: 45.52949094615384
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000146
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
source_script: pipeline/manual/91000146.py
model_file: models/oregon/multnomah/models-by-gers/53990bc7-69c8-4590-968b-274d13d37d6b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70430396153846
  lat: 45.52949094615384
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 0103000000010000000d0000004f8afb3413ad5ec017d3f13dc8c34640afa93d3613ad5ec07032607fc8c34640433866d913ad5ec08e791d71c8c346409d3bb0d213ad5ec005961238c8c34640378710fc14ad5ec040248d1bc8c34640a89e16cd14ad5ec0ccbd1b66c3c34640209095a913ad5ec0fb6fca81c3c34640f00bf9b113ad5ec072721afdc3c346400ecc1b7112ad5ec066683c11c4c3464062ca767412ad5ec0fb0d6ec6c4c34640cd3b4ed111ad5ec0ddc6b0d4c4c346406e4a1ef411ad5ec0db44775ac8c346404f8afb3413ad5ec017d3f13dc8c34640
  bbox:
  - -122.7044058
  - 45.5294006
  - -122.7042125
  - 45.5295562
  index_anchor_offset_m: 0.55
---

# 91000146 — Johnson, C. D., House

2582 NW. Lovejoy St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `53990bc7-69c8-4590-968b-274d13d37d6b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000146.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**91000146 — Johnson, C. D., House, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 2.5st Colonial Revival near-square 41x43ft weatherboard, gambrel roof bellcast eaves modillion cornice, north symmetrical entry facade broken pediment over portico, Tuscan columns square architrave porch+balustrade, corner pilasters, dormers; photos north front, south/west, west gambrel
Model: eave 6.6 m, total 10.4 m, floors 2, roof gambrel, front azimuth 0, GERS 53990bc7-69c8-4590-968b-274d13d37d6b, footprint area 211 m2, queue height 9.0, queue floors 3, score 77.4. Bespoke features: columns_front(b,FRONT,2,3.7,depth=2.2,width_frac=0.3,r=0.4); pediment_front(b,FRONT,3.7,5.2,width_frac=0.42,depth=2.0); balconies_front(b,FRONT,2,EAVE,count=1); dormers_front(b,FRONT,2,EAVE,TOTAL); band(b,6.25,6.6,'trim',0.2)
Iterations: render1 viewed against nomination photo/text. Fix: render1 vs photo: entry portico too shallow; deepened Tuscan columns, raised chimney. Render2 regenerated after fix and viewed.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W; ensemble secondary buildings not in matched footprint noted where applicable
Files: pipeline/manual/91000146.py; models/oregon/by-gers/53990bc7-69c8-4590-968b-274d13d37d6b/model.gltf + metadata.json; render1, render2, 91000146-REVIEW.md


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 from `conflation/oregon/cache/91000146-Text.pdf` and viewed nomination photos (`conflation/oregon/cache/91000146-Photos.pdf`, first photo pages) and render2 before fixing. Largest discrepancy / fix: gambrel roof with bellcast eaves read as a plain steep gable and the broken-pediment portico was tiny; lowered the ridge toward the gambrel profile and deepened the portico pediment/columns (gambrel approximation remains labelled in the script).

Regenerated from bespoke `pipeline/manual/91000146.py`; render3:
render3, viewed against the nomination
photo/text. Overture footprint/GERS roots the model; nomination canonical
for form. No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
