---
nrhp_ref: '76001584'
nrhp_refs_all:
- '76001584'
name: Equitable Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 421 SW 6th Ave.
gers_id: 10573b93-5485-4593-89ff-0dfad9d2a7d1
status: finished
publishable: true
held_reason: null
lon: -122.67809682222222
lat: 45.520866733333335
eave_height_m: 47.0
total_height_m: 50.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001584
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
source_script: pipeline/manual/76001584.py
model_file: models/oregon/multnomah/models-by-gers/10573b93-5485-4593-89ff-0dfad9d2a7d1.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67809682222222
  lat: 45.520866733333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e3c62de667ab5ec0ae6aa400acc24640ff04172b6aab5ec000cadfbda3c2464071af271568ab5ec09519259ea2c24640af91c94e64ab5ec0f59d5f94a0c24640b1a371a85fab5ec0932a9b83b1c24640a961646e63ab5ec09ee6898cb3c246400217bf8465ab5ec0099744acb4c2464025bcf37a66ab5ec08896862bb1c24640e3c62de667ab5ec0ae6aa400acc24640
  bbox:
  - -122.678355
  - 45.5205255
  - -122.6777135
  - 45.5211387
  index_anchor_offset_m: 13.18
---

# 76001584 — Equitable Building

421 SW 6th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `10573b93-5485-4593-89ff-0dfad9d2a7d1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001584.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Q
- u
- e
- u
- e
-  
- 1
- 4
-  
- f
- l
- o
- o
- r
- s
- /
- 5
- 9
- m
-  
- v
- s
-  
- t
- e
- x
- t
-  
- 1
- 2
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
- 1
- 2
-  
- s
- t
- o
- r
- i
- e
- s
-  
- +
-  
- p
- e
- n
- t
- h
- o
- u
- s
- e
- ,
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

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001584 Equitable Building - manual model review**

Status: publishable
GERS: 10573b93-5485-4593-89ff-0dfad9d2a7d1
Script: pipeline/manual/76001584.py
Packet: models/oregon/by-gers/10573b93-5485-4593-89ff-0dfad9d2a7d1/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 1948 12-story glass/aluminum slab, green-tinted glass, anodized spandrels, expressed frame, ground set back on piloti, marquee, flat roof.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Queue 14 floors/59m vs text 12 stories; modelled 12 stories + penthouse, discrepancy noted.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
