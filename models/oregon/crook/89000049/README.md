---
nrhp_ref: '89000049'
nrhp_refs_all:
- '89000049'
name: Elliott, Marion Reed, House
state: oregon
county: Crook
county_slug: crook
city: Prineville
address: 305 W. First St.
gers_id: 34dec750-5e80-4a46-89b3-27c4016855c1
status: finished
publishable: true
held_reason: null
lon: -120.84979538
lat: 44.3014066
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000049.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000049.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000049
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
source_script: pipeline/manual/89000049.py
model_file: models/oregon/crook/models-by-gers/34dec750-5e80-4a46-89b3-27c4016855c1.gltf
index: models/oregon/crook/index.yaml
anchor:
  lon: -120.84979538
  lat: 44.3014066
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004b3151ce61365ec0f4609c099726464020a633e664365ec0485ff70c97264640dee4b7e864365ec0514eb4ab90264640d4cf40d161365ec0920f30a9902646404b3151ce61365ec0f4609c0997264640
  bbox:
  - -120.849909
  - 44.3012897
  - -120.8497196
  - 44.3014847
  index_anchor_offset_m: 2.63
---

# 89000049 — Elliott, Marion Reed, House

305 W. First St., Prineville, Crook County, Oregon.

Status **finished**. GERS `34dec750-5e80-4a46-89b3-27c4016855c1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000049.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- 1
- 2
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
- p
- l
- a
- u
- s
- i
- b
- l
- e
-  
- f
- o
- r
-  
- h
- o
- u
- s
- e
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

**89000049 Elliott, Marion Reed, House - manual model review**

Status: publishable
GERS: 34dec750-5e80-4a46-89b3-27c4016855c1
Script: pipeline/manual/89000049.py
Packet: models/oregon/by-gers/34dec750-5e80-4a46-89b3-27c4016855c1/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 2.5-story Queen Anne/Colonial weatherboard, basalt foundation, cross-axial pedimented gables, south pavilion polygonal bay + wrap veranda Tuscan, tall narrow windows.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
NRHP point 12m from footprint; footprint dims plausible for house, publishable with note.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
