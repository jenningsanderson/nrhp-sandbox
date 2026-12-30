---
nrhp_ref: 06000097
nrhp_refs_all:
- 06000097
name: Enterprise Planing Mill
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 50 SE Yamhill St.
gers_id: 51ca6b1d-704a-421c-87a4-9071394b3525
status: finished
publishable: true
held_reason: null
lon: -122.66546306666667
lat: 45.515663133333334
eave_height_m: 7.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000097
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
source_script: pipeline/manual/06000097.py
model_file: models/oregon/multnomah/models-by-gers/51ca6b1d-704a-421c-87a4-9071394b3525.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66546306666667
  lat: 45.515663133333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000251c1fd294aa5ec0d79af749ffc14640313d06d094aa5ec046787b1002c24640d21dc4ce94aa5ec01c21a8bf03c24640b1ec38349baa5ec0815ce2c803c246403a8b28379baa5ec0a7165b52ffc14640251c1fd294aa5ec0d79af749ffc14640
  bbox:
  - -122.6657236
  - 45.5156033
  - -122.6653325
  - 45.5157405
  index_anchor_offset_m: 5.42
---

# 06000097 — Enterprise Planing Mill

50 SE Yamhill St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `51ca6b1d-704a-421c-87a4-9071394b3525`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- 1
- 9
- 8
- 8
-  
- e
- a
- s
- t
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
- e
- x
- c
- l
- u
- d
- e
- d
- /
- l
- a
- b
- e
- l
- l
- e
- d
-  
- i
- n
-  
- g
- a
- p
- s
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
- m
- a
- i
- n
-  
- b
- l
- o
- c
- k
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06000097 Enterprise Planing Mill - manual model review**

Status: publishable
GERS: 51ca6b1d-704a-421c-87a4-9071394b3525
Script: pipeline/manual/06000097.py
Packet: models/oregon/by-gers/51ca6b1d-704a-421c-87a4-9071394b3525/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 2-story board-formed concrete, flat parapet, square pilasters recessed bays, plain signage panel between floors, banks of 6/6 sash, sliding loading doors, south parapet higher.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
1988 east addition excluded/labelled in gaps; footprint rectangular main block.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
