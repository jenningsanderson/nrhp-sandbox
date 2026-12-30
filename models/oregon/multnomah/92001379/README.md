---
nrhp_ref: '92001379'
nrhp_refs_all:
- '92001379'
name: Green, Bertha M. and Marie A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2610 SW. Vista Ave.
gers_id: 1339cfef-e68c-4fc9-a1ec-a000f1b6ab7c
status: finished
publishable: true
held_reason: null
lon: -122.70304377142858
lat: 45.50824801428571
eave_height_m: 6.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001379.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001379.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001379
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
source_script: pipeline/manual/92001379.py
model_file: models/oregon/multnomah/models-by-gers/1339cfef-e68c-4fc9-a1ec-a000f1b6ab7c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70304377142858
  lat: 45.50824801428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000259a9bcafdac5ec0b27f9e060cc14640a217a4cffdac5ec00fe6c0bc11c14640f482f4b9ffac5ec0802bd9b111c14640f482f4b9ffac5ec028aac8320ec14640e348b1edfeac5ec028aac8320ec1464066cba8e8feac5ec0f4401a040cc14640259a9bcafdac5ec0b27f9e060cc14640
  bbox:
  - -122.7031083
  - 45.5081792
  - -122.7029902
  - 45.5083538
  index_anchor_offset_m: 5.67
---

# 92001379 — Green, Bertha M. and Marie A., House

2610 SW. Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1339cfef-e68c-4fc9-a1ec-a000f1b6ab7c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001379.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- H
- i
- l
- l
- s
- i
- d
- e
-  
- d
- a
- y
- l
- i
- g
- h
- t
-  
- g
- r
- o
- u
- n
- d
-  
- f
- l
- o
- o
- r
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
- t
- o
-  
- g
- r
- a
- d
- e
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001379 Green, Bertha M. and Marie A., House - manual model review**

Status: publishable
GERS: 1339cfef-e68c-4fc9-a1ec-a000f1b6ab7c
Script: pipeline/manual/92001379.py
Packet: models/oregon/by-gers/1339cfef-e68c-4fc9-a1ec-a000f1b6ab7c/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 28x39ft main + back addition, 2-story roughcast stucco, low hip central chimney, copper bellcast hood, oval windows E/W, north symmetrical french doors, metal casement groups, south ells.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Hillside daylight ground floor simplified to grade.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
