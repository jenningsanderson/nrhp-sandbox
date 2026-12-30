---
nrhp_ref: '100001773'
nrhp_refs_all:
- '100001773'
name: Foster-Simmons House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 417 E. 13th Ave.
gers_id: fcd1e9c6-cd45-4282-b7b0-0e8f3d26c3b6
status: finished
publishable: true
held_reason: null
lon: -123.0864527142857
lat: 44.045737714285714
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001773
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: null
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100001773.py
model_file: models/oregon/lane/models-by-gers/fcd1e9c6-cd45-4282-b7b0-0e8f3d26c3b6.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.0864527142857
  lat: 44.045737714285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000066bd18ca89c55ec0d124b1a4dc054640f549eeb089c55ec09d7fbbecd7054640b5a84f7287c55ec03e7782fdd70546406de2e47e87c55ec08aac3594da054640e42cec6987c55ec05b28999cda0546409d66817687c55ec04298dbbddc05464066bd18ca89c55ec0d124b1a4dc054640
  bbox:
  - -123.086535
  - 44.045652
  - -123.08639
  - 44.045799
  index_anchor_offset_m: 4.94
---

# 100001773 — Foster-Simmons House

417 E. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `fcd1e9c6-cd45-4282-b7b0-0e8f3d26c3b6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100001773.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- o
- m
- i
- n
- a
- t
- i
- o
- n
-  
- p
- h
- o
- t
- o
- s
-  
- n
- o
- t
-  
- d
- i
- g
- i
- t
- i
- z
- e
- d
-  
- i
- n
-  
- T
- e
- x
- t
-  
- P
- D
- F
- ;
-  
- l
- a
- b
- e
- l
- l
- e
- d
-  
- f
- i
- g
- u
- r
- e
- /
- p
- l
- a
- n
- -
- r
- e
- v
- i
- e
- w
- e
- d
- ,
-  
- n
- o
- t
-  
- f
- u
- l
- l
-  
- p
- h
- o
- t
- o
-  
- s
- e
- t
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100001773 Foster-Simmons House - manual model review**

Status: publishable
GERS: fcd1e9c6-cd45-4282-b7b0-0e8f3d26c3b6
Script: pipeline/manual/100001773.py
Packet: models/oregon/by-gers/fcd1e9c6-cd45-4282-b7b0-0e8f3d26c3b6/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text-embedded-or-separate-photos

### Evidence read/viewed
Text read; photos separate/not in Text PDF, 1987 figure + plans viewed: 30x40ft 2.5-story Craftsman, south offset porch concrete piers, east porte-cochere, clapboard/shingle beltcourse, dormers E/W, west oriel.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Nomination photos not digitized in Text PDF; labelled figure/plan-reviewed, not full photo set.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
