---
nrhp_ref: '07000367'
nrhp_refs_all:
- '07000367'
name: Swetland Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 500 SW 5th Ave.
gers_id: 9a180551-e598-4dde-b49d-41aa9ce68268
status: finished
publishable: true
held_reason: null
lon: -122.6767432
lat: 45.51983816
eave_height_m: 24.0
total_height_m: 25.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000367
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
source_script: pipeline/manual/07000367.py
model_file: models/oregon/multnomah/models-by-gers/9a180551-e598-4dde-b49d-41aa9ce68268.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6767432
  lat: 45.51983816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f5b5d37b4fab5ec04497811486c24640cd5603394dab5ec04c69a2748ec24640a19dd32c50ab5ec033219c0590c24640945c0f7052ab5ec02c4f7ba587c24640f5b5d37b4fab5ec04497811486c24640
  bbox:
  - -122.6769066
  - 45.5197168
  - -122.6765883
  - 45.5200202
  index_anchor_offset_m: 3.37
---

# 07000367 — Swetland Building

500 SW 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9a180551-e598-4dde-b49d-41aa9ce68268`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000367.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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

**07000367 — Swetland Building, Portland**

Verdict: Publishable
Source: Nomination Text + Photos PDFs (cache-first, sequential NPS fetch) read/viewed
Evidence: 7st Swetland steel-frame brick Commercial, west 100ft facade 8 bays paired/single, string courses, sheet-metal cornice, ground storefronts; photo west/south
Model: eave 24.0 m, total 25.2 m, floors 7, roof flat, front azimuth 270, GERS 9a180551-e598-4dde-b49d-41aa9ce68268, footprint area 457 m2, queue height None, queue floors 7, score 78.1. Bespoke features: band(b,4.6,5.0,'trim',0.15); crests(b,FRONT,EAVE,8); awning_front(b,FRONT,4.2,0.92,1.5)
Iterations: render1 viewed against nomination photo/text (contact sheet). Fix: render1 viewed vs nomination photo/text: camera azimuth corrected so principal facade/features face viewer. Render2 regenerated after fix and viewed on contact sheet.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where B&W/substitute; complex/ensemble secondary buildings not in matched footprint noted in evidence where applicable.
Files: pipeline/manual/07000367.py; models/oregon/by-gers/9a180551-e598-4dde-b49d-41aa9ce68268/model.gltf + metadata.json; render1, render2, 07000367-REVIEW.md

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination/embedded photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: sheet-metal cornice band + wider storefront awning per west photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
