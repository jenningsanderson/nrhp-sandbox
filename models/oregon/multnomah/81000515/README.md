---
nrhp_ref: '81000515'
nrhp_refs_all:
- '81000515'
name: Dayton Apartment Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2056--2058 NW Flanders St.
gers_id: 3f516adc-3d6f-45fa-bfb2-1b0e161ed19d
status: finished
publishable: true
held_reason: null
lon: -122.69361652
lat: 45.525412419999995
eave_height_m: 9.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000515.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000515.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000515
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
source_script: pipeline/manual/81000515.py
model_file: models/oregon/multnomah/models-by-gers/3f516adc-3d6f-45fa-bfb2-1b0e161ed19d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69361652
  lat: 45.525412419999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006724e76965ac5ec084e0a76043c3464061f1e54f65ac5ec005be47a23cc34640daa3816962ac5ec0223317b83cc34640dfd6828362ac5ec0a255777643c346406724e76965ac5ec084e0a76043c34640
  bbox:
  - -122.6936898
  - 45.5252879
  - -122.6935066
  - 45.5254963
  index_anchor_offset_m: 2.66
---

# 81000515 — Dayton Apartment Building

2056--2058 NW Flanders St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3f516adc-3d6f-45fa-bfb2-1b0e161ed19d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000515.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- i
- d
- e
-  
- p
- r
- o
- j
- e
- c
- t
- i
- n
- g
-  
- b
- a
- y
- s
-  
- s
- i
- m
- p
- l
- i
- f
- i
- e
- d
-  
- t
- o
-  
- w
- i
- n
- d
- o
- w
-  
- r
- h
- y
- t
- h
- m
- ;
-  
- p
- a
- i
- n
- t
-  
- c
- o
- l
- o
- u
- r
-  
- f
- r
- o
- m
-  
- n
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
- t
- e
- x
- t
- ,
-  
- B
- /
- W
-  
- p
- h
- o
- t
- o
- s
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000515 Dayton Apartment Building - manual model review**

Status: publishable
GERS: 3f516adc-3d6f-45fa-bfb2-1b0e161ed19d
Script: pipeline/manual/81000515.py
Packet: models/oregon/by-gers/3f516adc-3d6f-45fa-bfb2-1b0e161ed19d/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 40x80ft 3-story hip-roof Colonial Revival frame, weatherboard (green at nomination), ashlar basement, north tetrastyle portico with decks, Ionic pilasters, dentil belt cornice, front dormer.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Side projecting bays simplified to window rhythm; paint colour from nomination text, B/W photos.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
