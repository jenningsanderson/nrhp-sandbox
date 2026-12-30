---
nrhp_ref: '91000813'
nrhp_refs_all:
- '91000813'
name: Hall, Hazel, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 104--106 NW. 22nd Pl.
gers_id: 272873a8-a621-4f96-b455-198274583a7e
status: finished
publishable: true
held_reason: null
lon: -122.6972219111111
lat: 45.5239702
eave_height_m: 7.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000813.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000813.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000813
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
source_script: pipeline/manual/91000813.py
model_file: models/oregon/multnomah/models-by-gers/272873a8-a621-4f96-b455-198274583a7e.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6972219111111
  lat: 45.5239702
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000007f3febd09fac5ec08d0dddec0fc34640aa0f24ef9cac5ec0bcbf8b0810c3464021883dfe9cac5ec02cf9331713c346409698c2de9fac5ec06787aefa12c34640377980dd9fac5ec0a3e716ba12c346408aea083ba0ac5ec0bb29e5b512c3464025afce31a0ac5ec0eb5795d810c34640315d88d59fac5ec0d415c7dc10c346407f3febd09fac5ec08d0dddec0fc34640
  bbox:
  - -122.6972797
  - 45.5239235
  - -122.6970785
  - 45.5240201
  index_anchor_offset_m: 3.48
---

# 91000813 — Hall, Hazel, House

104--106 NW. 22nd Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `272873a8-a621-4f96-b455-198274583a7e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000813.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- D
- u
- p
- l
- e
- x
-  
- c
- o
- n
- v
- e
- r
- s
- i
- o
- n
-  
- d
- o
- o
- r
- w
- a
- y
-  
- n
- o
- t
- e
- d
-  
- i
- n
-  
- t
- e
- x
- t
- ;
-  
- o
- r
- i
- g
- i
- n
- a
- l
-  
- w
- e
- s
- t
-  
- d
- o
- o
- r
- w
- a
- y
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

**91000813 Hall, Hazel, House - manual model review**

Status: publishable
GERS: 272873a8-a621-4f96-b455-198274583a7e
Script: pipeline/manual/91000813.py
Packet: models/oregon/by-gers/272873a8-a621-4f96-b455-198274583a7e/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 2.5-story Craftsman box, weatherboard/shingle, hip flared eaves brackets, dormers each side, west porch Tuscan, south leaded box window, polygonal bay.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Duplex conversion doorway noted in text; original west doorway modelled.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
