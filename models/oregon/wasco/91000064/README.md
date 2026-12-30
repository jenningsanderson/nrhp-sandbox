---
nrhp_ref: '91000064'
nrhp_refs_all:
- '91000064'
name: Glenn, Hugh, House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 100 W. Ninth St.
gers_id: f7d53745-b6fc-4824-a5bc-291b85c33132
status: finished
publishable: true
held_reason: null
lon: -121.1889813
lat: 45.59787894285715
eave_height_m: 5.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000064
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
source_script: pipeline/manual/91000064.py
model_file: models/oregon/wasco/models-by-gers/f7d53745-b6fc-4824-a5bc-291b85c33132.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.1889813
  lat: 45.59787894285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002e9e8bd0194c5ec05b15979988cc4640fe4465c31a4c5ec06ea0658286cc464065bdbd10174c5ec0e1c3db3983cc46409cd95317154c5ec08b57b49487cc4640e251cf27174c5ec08aada06989cc4640a6eeca2e184c5ec0624ed02687cc46402e9e8bd0194c5ec05b15979988cc4640
  bbox:
  - -121.1891335
  - 45.5977547
  - -121.1887873
  - 45.5979435
  index_anchor_offset_m: 8.76
---

# 91000064 — Glenn, Hugh, House

100 W. Ninth St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `f7d53745-b6fc-4824-a5bc-291b85c33132`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000064.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- F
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
- o
- t
- a
- t
- e
- d
- /
- l
- a
- r
- g
- e
- r
-  
- i
- n
- c
- l
- .
-  
- p
- o
- r
- c
- h
- e
- s
- ;
-  
- t
- u
- r
- r
- e
- t
-  
- p
- o
- s
- i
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
- p
- h
- o
- t
- o
- s
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000064 Glenn, Hugh, House - manual model review**

Status: publishable
GERS: f7d53745-b6fc-4824-a5bc-291b85c33132
Script: pipeline/manual/91000064.py
Packet: models/oregon/by-gers/f7d53745-b6fc-4824-a5bc-291b85c33132/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 24x40ft 1.5-story Queen Anne weatherboard, hip + gabled north projection, turret over front porch, dormers E/W, bay north, porches N/E, tall segmental windows label molds.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Footprint rotated/larger incl. porches; turret position approx from photos.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
