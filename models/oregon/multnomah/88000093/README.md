---
nrhp_ref: '88000093'
nrhp_refs_all:
- '88000093'
name: Envoy Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2336 SW Osage
gers_id: 58ccf79a-750e-40b2-8f15-6076b2ac9e48
status: finished
publishable: true
held_reason: null
lon: -122.6999022
lat: 45.52293365714286
eave_height_m: 20.5
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000093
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
source_script: pipeline/manual/88000093.py
model_file: models/oregon/multnomah/models-by-gers/58ccf79a-750e-40b2-8f15-6076b2ac9e48.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6999022
  lat: 45.52293365714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000dd596034d0ac5ec01eba4505f3c24640f27d71a9caac5ec0752ca51dedc24640ffc46dd9c6ac5ec0ef74e789e7c24640123933b0c4ac5ec0dbcf7355eac24640c9320e3fc9ac5ec00e277a2af1c24640fc8f4c87ceac5ec076df313cf6c24640dd596034d0ac5ec01eba4505f3c24640
  bbox:
  - -122.7002078
  - 45.522691
  - -122.6995049
  - 45.5231395
  index_anchor_offset_m: 4.76
---

# 88000093 — Envoy Apartment Building

2336 SW Osage, Portland, Multnomah County, Oregon.

Status **finished**. GERS `58ccf79a-750e-40b2-8f15-6076b2ac9e48`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000093.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Q
- u
- e
- u
- e
-  
- h
- e
- i
- g
- h
- t
-  
- 1
- 2
- .
- 0
- m
- /
- 6
-  
- f
- l
- o
- o
- r
- s
-  
- c
- o
- n
- t
- r
- a
- d
- i
- c
- t
- s
-  
- t
- e
- x
- t
- /
- p
- h
- o
- t
- o
- s
-  
- 7
-  
- s
- t
- o
- r
- i
- e
- s
- ;
-  
- m
- o
- d
- e
- l
- l
- e
- d
-  
- ~
- 2
- 1
- m
- ,
-  
- h
- e
- i
- g
- h
- t
-  
- d
- i
- s
- c
- r
- e
- p
- a
- n
- c
- y
-  
- n
- o
- t
- e
- d
- .
-  
- H
- i
- l
- l
- s
- i
- d
- e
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
- i
- r
- r
- e
- g
- u
- l
- a
- r
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000093 Envoy Apartment Building - manual model review**

Status: publishable
GERS: 58ccf79a-750e-40b2-8f15-6076b2ac9e48
Script: pipeline/manual/88000093.py
Packet: models/oregon/by-gers/58ccf79a-750e-40b2-8f15-6076b2ac9e48/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 7-story pink/white stucco Mediterranean, symmetrical north elevation steel sash, central bay entry/balconies/eagle pediment/Envoy sign, belt course 6-7, bevelled cornice, red-tile end roofs.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Queue height 12.0m/6 floors contradicts text/photos 7 stories; modelled ~21m, height discrepancy noted. Hillside footprint irregular.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
