---
nrhp_ref: '100000725'
nrhp_refs_all:
- '100000725'
name: Harris, Dr. Homer H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4116 SW. Tualatin Ave.
gers_id: 84c27ab7-0347-4dec-b7ac-8f0c4ddc95e8
status: finished
publishable: true
held_reason: null
lon: -122.70031261666666
lat: 45.494139866666664
eave_height_m: 4.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100000725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100000725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100000725
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''type'': ''dimension-variance'', ''textFootprintFt'': ''130x60'', ''queueDimsM'':
    ''21.7x9.8'', ''distanceM'': 29.7}'
  gaps_count: null
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/100000725.py
model_file: models/oregon/multnomah/models-by-gers/84c27ab7-0347-4dec-b7ac-8f0c4ddc95e8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70031261666666
  lat: 45.494139866666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000bf40b566d0ac5ec02dc1f39c3ebf4640b31fce68d0ac5ec026ca390c41bf4640a7fee66ad0ac5ec0cd50267f41bf4640e07ab9f4d4ac5ec07952cb7b41bf4640223c35f2d4ac5ec04503c2983ebf4640bf40b566d0ac5ec02dc1f39c3ebf4640
  bbox:
  - -122.7004978
  - 45.4940978
  - -122.7002198
  - 45.4941863
  index_anchor_offset_m: 3.64
---

# 100000725 — Harris, Dr. Homer H., House

4116 SW. Tualatin Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `84c27ab7-0347-4dec-b7ac-8f0c4ddc95e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100000725.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'type': 'dimension-variance', 'textFootprintFt': '130x60', 'queueDimsM': '21.7x9.8', 'distanceM': 29.7}

## Gaps

- T
- e
- x
- t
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
- 1
- 3
- 0
- x
- 6
- 0
- f
- t
-  
- v
- s
-  
- q
- u
- e
- u
- e
-  
- 2
- 1
- .
- 7
- x
- 9
- .
- 8
- m
- /
- 2
- 1
- 2
- m
- 2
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
- (
- d
- e
- c
- k
- s
- /
- l
- o
- t
-  
- i
- n
-  
- t
- e
- x
- t
-  
- f
- i
- g
- u
- r
- e
- )
- ;
-  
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
- 2
- 9
- .
- 7
- m
-  
- a
- w
- a
- y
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
- a
- r
- e
- a
-  
- m
- a
- t
- c
- h
- e
- s
-  
- h
- o
- u
- s
- e
-  
- f
- l
- o
- o
- r
-  
- a
- r
- e
- a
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
- m
- i
- s
- m
- a
- t
- c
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

**100000725 Harris, Dr. Homer H., House - manual model review**

Status: publishable
GERS: 84c27ab7-0347-4dec-b7ac-8f0c4ddc95e8
Script: pipeline/manual/100000725.py
Packet: models/oregon/by-gers/84c27ab7-0347-4dec-b7ac-8f0c4ddc95e8/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text-embedded-or-separate-photos

### Evidence read/viewed
Scanned text read as page images + embedded interior/exterior photos: 1-story over raised basement Northwest Regional, shallow asymmetrical gable exposed rafters deep fascia, shingle/vertical wood, south entry, fixed window banks, west clerestory + garage, east deck.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Text footprint 130x60ft vs queue 21.7x9.8m/212m2 discrepancy (decks/lot in text figure); NRHP point 29.7m away; footprint area matches house floor area, publishable with mismatch note.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: {"type": "dimension-variance", "textFootprintFt": "130x60", "queueDimsM": "21.7x9.8", "distanceM": 29.7}

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
