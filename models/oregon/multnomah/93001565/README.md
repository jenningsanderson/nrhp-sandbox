---
nrhp_ref: '93001565'
nrhp_refs_all:
- '93001565'
name: Haycox, Ernest, Estate
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4700 SW. Humphrey Blvd.
gers_id: 14985cab-af80-4566-b790-43cb78d72c63
status: finished
publishable: true
held_reason: null
lon: -122.72505630370371
lat: 45.504827129629625
eave_height_m: 5.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001565.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001565.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001565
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
source_script: pipeline/manual/93001565.py
model_file: models/oregon/multnomah/models-by-gers/14985cab-af80-4566-b790-43cb78d72c63.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.72505630370371
  lat: 45.504827129629625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001b000000fbf48e0967ae5ec0de8fdb2f9fc04640dd96c80567ae5ec0495a3b9b9fc04640e2676d6468ae5ec0a89086ae9fc04640cb259f6868ae5ec0ae39515c9fc0464077dcf0bb69ae5ec00e709c6f9fc04640cada4bbf69ae5ec067e9affc9ec0464005662a696aae5ec061e4c0069fc046401da8f8646aae5ec05b3bf6589fc046408253c48e6bae5ec014758b659fc04640816acda06bae5ec03e1416269dc046409a53138e6aae5ec0219f46109dc046404755b88a6aae5ec0d35d23939dc04640b2af86d569ae5ec06e22e9899dc046408847e2e569ae5ec0e6ce4c309cc04640c0b167cf65ae5ec0f8af07ee9bc0464084f5dac765ae5ec0090154cc9cc04640b4ef405365ae5ec0b602f9c89cc046408b70935165ae5ec08c27277f9cc046408c37e80162ae5ec06f8445459cc04640f86008ef61ae5ec08b7d13549ec04640df8b2fda63ae5ec0796e46729ec04640f7cdfdd563ae5ec073c57bc49ec04640b4aa251d65ae5ec067bb9dd89ec04640a9893e1f65ae5ec0c7dd7b139ec04640676902a065ae5ec05698631e9ec046404f5546c865ae5ec0ba151d249fc04640fbf48e0967ae5ec0de8fdb2f9fc04640
  bbox:
  - -122.7253191
  - 45.5047586
  - -122.7247274
  - 45.5048731
  index_anchor_offset_m: 2.84
---

# 93001565 — Haycox, Ernest, Estate

4700 SW. Humphrey Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `14985cab-af80-4566-b790-43cb78d72c63`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001565.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- L
- o
- n
- g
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
- i
- n
- c
- l
- u
- d
- e
- s
-  
- w
- i
- n
- g
- s
- ;
-  
- c
- e
- n
- t
- r
- e
-  
- b
- l
- o
- c
- k
-  
- r
- o
- o
- t
- e
- d
-  
- a
- t
-  
- c
- e
- n
- t
- r
- o
- i
- d
- ,
-  
- w
- i
- n
- g
-  
- h
- e
- i
- g
- h
- t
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
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001565 Haycox, Ernest, Estate - manual model review**

Status: publishable
GERS: 14985cab-af80-4566-b790-43cb78d72c63
Script: pipeline/manual/93001565.py
Packet: models/oregon/by-gers/14985cab-af80-4566-b790-43cb78d72c63/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: centre 32x60ft 2-story white brick Georgian, 1.5-story wings + east service/garage, north projecting bay Palladian, paired 6/6 black shutters, south 2-story portico curved bay, parapet chimneys.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Long footprint includes wings; centre block rooted at centroid, wing heights simplified.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
