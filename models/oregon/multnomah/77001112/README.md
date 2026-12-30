---
nrhp_ref: '77001112'
nrhp_refs_all:
- '77001112'
name: Hamilton Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 529 SW 3rd Ave.
gers_id: 175f2eb6-9942-411d-869a-3111d90be7b4
status: finished
publishable: true
held_reason: null
lon: -122.67534673999998
lat: 45.51925986
eave_height_m: 25.0
total_height_m: 26.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001112.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001112.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001112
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
source_script: pipeline/manual/77001112.py
model_file: models/oregon/multnomah/models-by-gers/175f2eb6-9942-411d-869a-3111d90be7b4.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67534673999998
  lat: 45.51925986
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004f54dbf236ab5ec0d64c632074c246407f68e6c935ab5ec0d4b0845a78c2464011cbc1c73bab5ec0ea14f5937bc2464016574bf03cab5ec0edb0d35977c246404f54dbf236ab5ec0d64c632074c24640
  bbox:
  - -122.6755944
  - 45.5191689
  - -122.675158
  - 45.5193963
  index_anchor_offset_m: 3.41
---

# 77001112 — Hamilton Building

529 SW 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `175f2eb6-9942-411d-869a-3111d90be7b4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001112.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- S
- i
- d
- e
-  
- w
- a
- l
- l
- s
-  
- p
- a
- r
- t
- y
-  
- w
- a
- l
- l
- s
-  
- t
- o
-  
- D
- e
- k
- u
- m
- /
- M
- a
- s
- o
- n
- i
- c
- ,
-  
- p
- l
- a
- i
- n
- ;
-  
- l
- i
- g
- h
- t
-  
- c
- o
- u
- r
- t
-  
- r
- e
- a
- r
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

**77001112 Hamilton Building - manual model review**

Status: publishable
GERS: 175f2eb6-9942-411d-869a-3111d90be7b4
Script: pipeline/manual/77001112.py
Packet: models/oregon/by-gers/175f2eb6-9942-411d-869a-3111d90be7b4/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 50x100ft 6-story 90ft+ rust-brown pressed brick, off-white terra-cotta trim, east 4 equal bays paired sash, granite ground columns Greek Ionic, frieze festoons, grand modillion cornice, name panel.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Side walls party walls to Dekum/Masonic, plain; light court rear not modelled.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
