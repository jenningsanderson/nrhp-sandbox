---
nrhp_ref: '04001262'
nrhp_refs_all:
- '04001262'
name: Downing Building
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 1033-1035 NW Bond St.
gers_id: 12e3366b-8cef-4b4d-b8a3-f8ae749f90d1
status: finished
publishable: true
held_reason: null
lon: -121.31200243333335
lat: 44.05965375
eave_height_m: 7.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001262.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001262.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001262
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
source_script: pipeline/manual/04001262.py
model_file: models/oregon/deschutes/models-by-gers/12e3366b-8cef-4b4d-b8a3-f8ae749f90d1.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31200243333335
  lat: 44.05965375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000600000063c790adf8535ec082a2c38da507464098d41a94fa535ec03c5e9214a2074640d588aaa9f6535ec0df9513a39d074640a17b20c3f4535ec025da441ca1074640c9c04bbaf7535ec011ed1978a407464063c790adf8535ec082a2c38da5074640
  bbox:
  - -121.3121691
  - 44.0594982
  - -121.3118141
  - 44.0597398
  index_anchor_offset_m: 3.94
---

# 04001262 — Downing Building

1033-1035 NW Bond St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `12e3366b-8cef-4b4d-b8a3-f8ae749f90d1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04001262.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- R
- e
- a
- r
-  
- c
- o
- o
- l
- e
- r
-  
- a
- d
- d
- i
- t
- i
- o
- n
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
- i
- n
- t
- o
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
- n
- o
- t
- c
- h
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04001262 Downing Building - manual model review**

Status: publishable
GERS: 12e3366b-8cef-4b4d-b8a3-f8ae749f90d1
Script: pipeline/manual/04001262.py
Packet: models/oregon/by-gers/12e3366b-8cef-4b4d-b8a3-f8ae749f90d1/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 80x50ft 2-story masonry, flat roof parapet, stepped central parapet east, tuff quoins, 5 upper windows radiating voussoirs, storefronts, stucco south.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Rear cooler additions simplified into footprint notch.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
