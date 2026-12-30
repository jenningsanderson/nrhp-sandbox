---
nrhp_ref: 07001129
nrhp_refs_all:
- 07001129
name: Failing Office Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 620 SW. 5th Ave.
gers_id: 3fbebc87-2c0b-4424-85ec-2918c7dc6567
status: finished
publishable: true
held_reason: null
lon: -122.67707184000001
lat: 45.51916464
eave_height_m: 46.5
total_height_m: 48.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001129
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''type'': ''solid-footprint-vs-U-plan'', ''note'': ''east light well internal,
    footprint is outer square''}'
  gaps_count: null
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/07001129.py
model_file: models/oregon/multnomah/models-by-gers/3fbebc87-2c0b-4424-85ec-2918c7dc6567.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67707184000001
  lat: 45.51916464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000079d44e8358ab5ec0c62f61d971c2464017df066b52ab5ec0c70dbf9b6ec2464019e8da1750ab5ec005c58f3177c246407bdd223056ab5ec003e7316f7ac2464079d44e8358ab5ec0c62f61d971c24640
  bbox:
  - -122.6772774
  - 45.5190005
  - -122.6767635
  - 45.5193614
  index_anchor_offset_m: 4.39
---

# 07001129 — Failing Office Building

620 SW. 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3fbebc87-2c0b-4424-85ec-2918c7dc6567`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001129.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'type': 'solid-footprint-vs-U-plan', 'note': 'east light well internal, footprint is outer square'}

## Gaps

- T
- e
- x
- t
-  
- U
- -
- p
- l
- a
- n
-  
- d
- e
- e
- p
-  
- e
- a
- s
- t
-  
- l
- i
- g
- h
- t
-  
- w
- e
- l
- l
-  
- n
- o
- t
-  
- i
- n
-  
- s
- o
- l
- i
- d
-  
- s
- q
- u
- a
- r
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
- s
- o
- l
- i
- d
-  
- o
- u
- t
- l
- i
- n
- e
- ,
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
- l
- a
- b
- e
- l
- l
- e
- d
- .
-  
- P
- h
- o
- t
- o
- s
-  
- s
- e
- p
- a
- r
- a
- t
- e
-  
- f
- r
- o
- m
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
- h
- i
- s
- t
- o
- r
- i
- c
-  
- i
- m
- a
- g
- e
- s
-  
- v
- i
- e
- w
- e
- d
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07001129 Failing Office Building - manual model review**

Status: publishable
GERS: 3fbebc87-2c0b-4424-85ec-2918c7dc6567
Script: pipeline/manual/07001129.py
Packet: models/oregon/by-gers/3fbebc87-2c0b-4424-85ec-2918c7dc6567/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text-embedded-or-separate-photos

### Evidence read/viewed
Text + historic photos in nomination: 12-story (6+6), yellow brick shaft floors 3-10, white terra-cotta capital top 2 + elaborate cornice, 5 bays primary facades, retail base, fire escapes.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Text U-plan deep east light well not in solid square footprint; modelled solid outline, mismatch labelled. Photos separate from Text PDF; historic images viewed.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: {"type": "solid-footprint-vs-U-plan", "note": "east light well internal, footprint is outer square"}

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
