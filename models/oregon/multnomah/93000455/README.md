---
nrhp_ref: '93000455'
nrhp_refs_all:
- '93000455'
name: Goodman, Joseph, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 240 NW. Twentieth Ave.
gers_id: caa263a7-73fa-4d02-acdb-53de40dc3043
status: finished
publishable: true
held_reason: null
lon: -122.69204778461538
lat: 45.524778653846155
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000455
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
source_script: pipeline/manual/93000455.py
model_file: models/oregon/multnomah/models-by-gers/caa263a7-73fa-4d02-acdb-53de40dc3043.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69204778461538
  lat: 45.524778653846155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000004a7b832f4cac5ec0305a91e22dc34640cdfd7a2a4cac5ec0a277cf262cc346408b9823754cac5ec078f821252cc3464050dc966d4cac5ec00877c2a629c34640b1d9363149ac5ec0d3ed36b929c346407b39a23149ac5ec0afcf9cf529c346403a7bc26d48ac5ec0978dcef929c34640b7f8ca7248ac5ec06d36fba82bc346401cbb9fae49ac5ec0c63945a22bc34640639813b449ac5ec02a9d595c2dc3464081ae22484aac5ec0d79efe582dc34640aa2dd0494aac5ec054d44fee2dc346404a7b832f4cac5ec0305a91e22dc34640
  bbox:
  - -122.6921666
  - 45.5247086
  - -122.6919207
  - 45.5248392
  index_anchor_offset_m: 2.66
---

# 93000455 — Goodman, Joseph, House

240 NW. Twentieth Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `caa263a7-73fa-4d02-acdb-53de40dc3043`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000455.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- L
- a
- t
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
-  
- d
- i
- r
- e
- c
- t
- i
- o
- n
-  
- a
- p
- p
- r
- o
- x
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
- l
- o
- o
- k
- o
- u
- t
-  
- b
- e
- a
- m
- s
-  
- o
- m
- i
- t
- t
- e
- d
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000455 Goodman, Joseph, House - manual model review**

Status: publishable
GERS: caa263a7-73fa-4d02-acdb-53de40dc3043
Script: pipeline/manual/93000455.py
Packet: models/oregon/by-gers/caa263a7-73fa-4d02-acdb-53de40dc3043/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 2.5-story clapboard, full front porch paired columns/X railing, centre oriel, wide eaves brackets, twin front/back gables quatrefoil bargeboards, side gables, red brick chimney.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Later addition direction approx from footprint; lookout beams omitted.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
