---
nrhp_ref: '85001183'
nrhp_refs_all:
- '85001183'
name: Frye, J. O., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2997 SW Fairview Blvd.
gers_id: 99043fb1-163f-41e7-973e-b68deb37a8fd
status: finished
publishable: true
held_reason: null
lon: -122.71209978571429
lat: 45.52137421428571
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001183.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001183.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001183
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
source_script: pipeline/manual/85001183.py
model_file: models/oregon/multnomah/models-by-gers/99043fb1-163f-41e7-973e-b68deb37a8fd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71209978571429
  lat: 45.52137421428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000003f0e396c91ad5ec0f327e08dbbc2464091ef52ea92ad5ec0eb2aee89bfc24640199c775295ad5ec0e6cf12bfbdc24640f60d4c6e94ad5ec029835957bbc24640fc8ba03193ad5ec02fcac749bcc24640cd38b29792ad5ec0f41373b5bac246403f0e396c91ad5ec0f327e08dbbc24640
  bbox:
  - -122.7122389
  - 45.5213229
  - -122.7120009
  - 45.5214703
  index_anchor_offset_m: 3.07
---

# 85001183 — Frye, J. O., House

2997 SW Fairview Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `99043fb1-163f-41e7-973e-b68deb37a8fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001183.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- R
- o
- l
- l
- e
- d
-  
- e
- a
- v
- e
- s
-  
- a
- p
- p
- r
- o
- x
- i
- m
- a
- t
- e
- d
-  
- w
- i
- t
- h
-  
- s
- t
- e
- e
- p
-  
- h
- i
- p
- /
- g
- a
- b
- l
- e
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
- l
- a
- r
- g
- e
- r
-  
- t
- h
- a
- n
-  
- m
- a
- i
- n
-  
- m
- a
- s
- s
-  
- (
- w
- i
- n
- g
- s
- /
- b
- a
- s
- e
- m
- e
- n
- t
- )
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001183 Frye, J. O., House - manual model review**

Status: publishable
GERS: 99043fb1-163f-41e7-973e-b68deb37a8fd
Script: pipeline/manual/85001183.py
Packet: models/oregon/by-gers/99043fb1-163f-41e7-973e-b68deb37a8fd/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 22x42ft main 1.5-story brick Storybook, rolled eaves low massing, hip ends inset dormers, living gable spider-web window, cylindrical entry dormer, arched doors, small casements.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Rolled eaves approximated with steep hip/gable; footprint larger than main mass (wings/basement).
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
