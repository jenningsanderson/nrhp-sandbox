---
nrhp_ref: '05001555'
nrhp_refs_all:
- '05001555'
name: First National Bank of Hood River
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 304 Oak St.
gers_id: ff8fe26d-3b00-4e97-a512-1e5be29280ef
status: finished
publishable: true
held_reason: null
lon: -121.51356150000001
lat: 45.70908011428571
eave_height_m: 8.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001555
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
source_script: pipeline/manual/05001555.py
model_file: models/oregon/hood_river/models-by-gers/ff8fe26d-3b00-4e97-a512-1e5be29280ef.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.51356150000001
  lat: 45.70908011428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000012b81a7edc605ec034ec9c0bc8da4640e74306a8df605ec09a27d714c8da4640821fd5b0df605ec05c566133c0da4640ff9cddb5df605ec0c8540b36bfda464070b77fc0de605ec009168733bfda46402a11f28bdc605ec06319d12cbfda464012b81a7edc605ec034ec9c0bc8da4640
  bbox:
  - -121.5136542
  - 45.7089592
  - -121.5134578
  - 45.709231
  index_anchor_offset_m: 3.36
---

# 05001555 — First National Bank of Hood River

304 Oak St., Hood River, Hood River County, Oregon.

Status **finished**. GERS `ff8fe26d-3b00-4e97-a512-1e5be29280ef`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001555.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- o
- r
- t
- h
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
-  
- p
- l
- a
- i
- n
- ;
-  
- w
- e
- s
- t
-  
- s
- t
- u
- c
- c
- o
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

**05001555 First National Bank of Hood River - manual model review**

Status: publishable
GERS: ff8fe26d-3b00-4e97-a512-1e5be29280ef
Script: pipeline/manual/05001555.py
Packet: models/oregon/by-gers/ff8fe26d-3b00-4e97-a512-1e5be29280ef/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 50x100ft 2-story red brick, shallow gable behind 8ft parapet, terra-cotta bracket cornice S/E, tripartite upper windows, soldier lintels, basement storefronts east, corner clock.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
North party wall plain; west stucco party wall simplified.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
