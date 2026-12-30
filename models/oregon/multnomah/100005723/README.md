---
nrhp_ref: '100005723'
nrhp_refs_all:
- '100005723'
name: Darcelle XV
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 208 NW 3rd Ave.
gers_id: 38dba975-a9c1-4cb0-bc24-052212ff6d57
status: finished
publishable: true
held_reason: null
lon: -122.67294485714285
lat: 45.52484020000001
eave_height_m: 11.2
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005723.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005723.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005723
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
source_script: pipeline/manual/100005723.py
model_file: models/oregon/multnomah/models-by-gers/38dba975-a9c1-4cb0-bc24-052212ff6d57.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67294485714285
  lat: 45.52484020000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000bea662be17ab5ec08e9e115b30c3464089d8bb9a17ab5ec0d4df015427c346408343b97e0bab5ec0f2b0f5b127c34640b91160a20bab5ec0ac6f05b930c346409a3a34d10cab5ec04634cbaf30c346403fcf55a90fab5ec029bffb9930c34640bea662be17ab5ec08e9e115b30c34640
  bbox:
  - -122.6733242
  - 45.5246377
  - -122.6725766
  - 45.5249244
  index_anchor_offset_m: 6.55
---

# 100005723 — Darcelle XV

208 NW 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `38dba975-a9c1-4cb0-bc24-052212ff6d57`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005723.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- o
- m
- i
- n
- a
- t
- i
- o
- n
-  
- f
- o
- c
- u
- s
- e
- s
-  
- o
- n
-  
- g
- r
- o
- u
- n
- d
- -
- f
- l
- o
- o
- r
-  
- v
- e
- n
- u
- e
- ;
-  
- u
- p
- p
- e
- r
- -
- f
- l
- o
- o
- r
-  
- b
- a
- y
-  
- r
- h
- y
- t
- h
- m
-  
- f
- r
- o
- m
-  
- e
- l
- e
- v
- a
- t
- i
- o
- n
-  
- d
- r
- a
- w
- i
- n
- g
- /
- p
- h
- o
- t
- o
- s
- ;
-  
- l
- i
- g
- h
- t
- w
- e
- l
- l
- s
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

**100005723 Darcelle XV - manual model review**

Status: publishable
GERS: 38dba975-a9c1-4cb0-bc24-052212ff6d57
Script: pipeline/manual/100005723.py
Packet: models/oregon/by-gers/38dba975-a9c1-4cb0-bc24-052212ff6d57/metadata.json + model.gltf
Renders: render1, render2, render3
Source: substitute-nomination

### Evidence read/viewed
Substitute nomination (NPS not digitized) read + photos viewed: 3-story off-white brick 1910 Foster Hotel, flat parapet roof, west storefronts, Darcelle two bays with x-transom, blade sign, entry canopy; footprint is whole building.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Nomination focuses on ground-floor venue; upper-floor bay rhythm from elevation drawing/photos; lightwells not modelled.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
