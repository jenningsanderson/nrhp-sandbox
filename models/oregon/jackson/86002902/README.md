---
nrhp_ref: '86002902'
nrhp_refs_all:
- '86002902'
name: Enders Building
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 250--300 E. Main St.
gers_id: 04fbfa07-6ff2-4b9c-8512-04a3bd3d4330
status: finished
publishable: true
held_reason: null
lon: -122.71174778571428
lat: 42.19524837142857
eave_height_m: 7.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002902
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
source_script: pipeline/manual/86002902.py
model_file: models/oregon/jackson/models-by-gers/04fbfa07-6ff2-4b9c-8512-04a3bd3d4330.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71174778571428
  lat: 42.19524837142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000004753e2df8cad5ec04fc35cf7fb184540ad80e7838aad5ec0f17edc7ef918454085dcfb0a88ad5ec0b368f0adfe18454022b6aadb8fad5ec008d858d3061945402cf9331793ad5ec0a1f7c6100019454023ed90ac8dad5ec03959b44afa1845404753e2df8cad5ec04fc35cf7fb184540
  bbox:
  - -122.7121027
  - 42.195114
  - -122.7114284
  - 42.1955208
  index_anchor_offset_m: 20.72
---

# 86002902 — Enders Building

250--300 E. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `04fbfa07-6ff2-4b9c-8512-04a3bd3d4330`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002902.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- F
- o
- o
- t
- p
- r
- i
- n
- t
-  
- L
- -
- s
- h
- a
- p
- e
-  
- m
- e
- r
- g
- e
- s
-  
- m
- a
- i
- n
- +
- a
- d
- d
- i
- t
- i
- o
- n
-  
- h
- e
- i
- g
- h
- t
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
- a
- t
-  
- m
- a
- i
- n
- -
- b
- l
- o
- c
- k
-  
- h
- e
- i
- g
- h
- t
-  
- w
- i
- t
- h
-  
- a
- d
- d
- i
- t
- i
- o
- n
-  
- n
- o
- t
- e
- d
- ,
-  
- C
- i
- t
- i
- z
- e
- n
- s
-  
- B
- a
- n
- k
-  
- a
- b
- u
- t
- t
- i
- n
- g
-  
- w
- e
- s
- t
-  
- n
- o
- t
-  
- m
- o
- d
- e
- l
- l
- e
- d
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002902 Enders Building - manual model review**

Status: publishable
GERS: 04fbfa07-6ff2-4b9c-8512-04a3bd3d4330
Script: pipeline/manual/86002902.py
Packet: models/oregon/by-gers/04fbfa07-6ff2-4b9c-8512-04a3bd3d4330/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: reinforced concrete, 1910 2-story main 7 Chicago bays + 1914 1-story addition, flat parapet, storefronts, centre hotel entry leaded transom, plain stucco addition cross bands.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Footprint L-shape merges main+addition heights; modelled at main-block height with addition noted, Citizens Bank abutting west not modelled.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
