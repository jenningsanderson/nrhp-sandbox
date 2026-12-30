---
nrhp_ref: '89000094'
nrhp_refs_all:
- '89000094'
name: Eugenia Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1314 SE Salmon
gers_id: 0cd155e5-a784-499c-b65b-39b8f22f076c
status: finished
publishable: true
held_reason: null
lon: -122.65226407999998
lat: 45.5141512
eave_height_m: 6.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000094.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000094.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000094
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
source_script: pipeline/manual/89000094.py
model_file: models/oregon/multnomah/models-by-gers/0cd155e5-a784-499c-b65b-39b8f22f076c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65226407999998
  lat: 45.5141512
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d37256fabfa95ec02376b7fcd1c14640bc3088febfa95ec003cc214eccc14640a5cc17c5bca95ec0864e1949ccc14640bd0ee6c0bca95ec0a6f8aef7d1c14640d37256fabfa95ec02376b7fcd1c14640
  bbox:
  - -122.6523434
  - 45.5140468
  - -122.6521456
  - 45.5142208
  index_anchor_offset_m: 2.46
---

# 89000094 — Eugenia Apartments

1314 SE Salmon, Portland, Multnomah County, Oregon.

Status **finished**. GERS `0cd155e5-a784-499c-b65b-39b8f22f076c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000094.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- R
- H
- P
-  
- p
- o
- i
- n
- t
-  
- 3
- 8
- .
- 8
- m
-  
- f
- r
- o
- m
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
- (
- n
- a
- m
- e
-  
- s
- i
- m
-  
- 1
- .
- 0
- )
- ;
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
- d
- i
- m
- s
-  
- m
- a
- t
- c
- h
-  
- a
- p
- a
- r
- t
- m
- e
- n
- t
-  
- f
- o
- r
- m
- ,
-  
- p
- u
- b
- l
- i
- s
- h
- a
- b
- l
- e
-  
- w
- i
- t
- h
-  
- n
- o
- t
- e
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000094 Eugenia Apartments - manual model review**

Status: publishable
GERS: 0cd155e5-a784-499c-b65b-39b8f22f076c
Script: pipeline/manual/89000094.py
Packet: models/oregon/by-gers/0cd155e5-a784-499c-b65b-39b8f22f076c/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 2-story pebble stucco, shallow hip, central 2-story north porch Doric + balustrade, 3 front dormers, side hip dormers, 4 brick chimneys, dentil cornice, elevated main floor.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
NRHP point 38.8m from footprint (name sim 1.0); footprint dims match apartment form, publishable with note.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
