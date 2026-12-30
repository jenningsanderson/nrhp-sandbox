---
nrhp_ref: '80003393'
nrhp_refs_all:
- '80003393'
name: Edwards, Jesse, House
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 402 S. College St.
gers_id: 85d5e168-ea36-4ec8-b4c7-00cc199557c7
status: finished
publishable: true
held_reason: null
lon: -122.9724858
lat: 45.29755
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003393.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003393.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003393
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
source_script: pipeline/manual/80003393.py
model_file: models/oregon/yamhill/models-by-gers/85d5e168-ea36-4ec8-b4c7-00cc199557c7.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -122.9724858
  lat: 45.29755
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000094c0e61c3cbe5ec03b38d89b18a6464021e527d53ebe5ec00bb43ba418a646400aa359d93ebe5ec09753026212a646407c7e18213cbe5ec0c7d79e5912a6464094c0e61c3cbe5ec03b38d89b18a64640
  bbox:
  - -122.972586
  - 45.297435
  - -122.972419
  - 45.297627
  index_anchor_offset_m: 2.47
---

# 80003393 — Edwards, Jesse, House

402 S. College St., Newberg, Yamhill County, Oregon.

Status **finished**. GERS `85d5e168-ea36-4ec8-b4c7-00cc199557c7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003393.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- o
- u
- t
- h
-  
- 5
- -
- b
- a
- y
-  
- g
- a
- r
- a
- g
- e
-  
- a
- t
- t
- a
- c
- h
- m
- e
- n
- t
-  
- n
- o
- t
-  
- c
- l
- e
- a
- r
- l
- y
-  
- i
- n
-  
- r
- e
- c
- t
- a
- n
- g
- u
- l
- a
- r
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
- o
- m
- i
- t
- t
- e
- d
- ,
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

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003393 Edwards, Jesse, House - manual model review**

Status: publishable
GERS: 85d5e168-ea36-4ec8-b4c7-00cc199557c7
Script: pipeline/manual/80003393.py
Packet: models/oregon/by-gers/85d5e168-ea36-4ec8-b4c7-00cc199557c7/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 2-story cross-plan frame, jerkin-head gables, wide frieze + brackets, tall thin sash Stick trim, 1915 wrap porch Tuscan Doric on brick piers, low hip porch roof.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
South 5-bay garage attachment not clearly in rectangular footprint; omitted, labelled.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
