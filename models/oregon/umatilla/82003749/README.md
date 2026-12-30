---
nrhp_ref: '82003749'
nrhp_refs_all:
- '82003749'
name: Hamley and Company Leather Goods Store
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 30 SE Court St.
gers_id: 5f9c3eab-d571-4e31-b9e7-79ef4e8da85f
status: finished
publishable: true
held_reason: null
lon: -118.78659451666665
lat: 45.672646566666664
eave_height_m: 8.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003749.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003749.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003749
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
source_script: pipeline/manual/82003749.py
model_file: models/oregon/umatilla/models-by-gers/5f9c3eab-d571-4e31-b9e7-79ef4e8da85f.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78659451666665
  lat: 45.672646566666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000b152414555b25dc0184e886f17d646403e0455a357b25dc03e810b0d1fd64640071335875ab25dc09e616a4b1dd6464002733e8658b25dc0cb9cd3d116d646401a42df2758b25dc0fbb0dea815d64640b152414555b25dc0184e886f17d64640
  bbox:
  - -118.7867754
  - 45.672536
  - -118.7864545
  - 45.6728226
  index_anchor_offset_m: 3.99
---

# 82003749 — Hamley and Company Leather Goods Store

30 SE Court St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `5f9c3eab-d571-4e31-b9e7-79ef4e8da85f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003749.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- E
- x
- c
- l
- u
- d
- e
- d
-  
- w
- e
- s
- t
- e
- r
- l
- y
-  
- s
- i
- n
- g
- l
- e
- -
- s
- t
- o
- r
- y
-  
- p
- o
- r
- t
- i
- o
- n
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
- m
- e
- r
- g
- e
- s
-  
- v
- o
- l
- u
- m
- e
- s
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003749 Hamley and Company Leather Goods Store - manual model review**

Status: publishable
GERS: 5f9c3eab-d571-4e31-b9e7-79ef4e8da85f
Script: pipeline/manual/82003749.py
Packet: models/oregon/by-gers/5f9c3eab-d571-4e31-b9e7-79ef4e8da85f/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: main 50x100ft 2-story + adjoining 1-story, Italianate brick corbel cornice pedimented parapet, segmental upper windows strip pilasters, storefront canopy, east segmental side.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Excluded westerly single-story portion simplified; footprint merges volumes.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
