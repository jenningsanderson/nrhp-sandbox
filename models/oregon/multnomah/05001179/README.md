---
nrhp_ref: 05001179
nrhp_refs_all:
- 05001179
name: Harrison Court Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1834 SW 5th Ave.
gers_id: e210cee7-9559-43f6-bc51-02e2896b91f2
status: finished
publishable: true
held_reason: null
lon: -122.68158057999999
lat: 45.51087018
eave_height_m: 10.6
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001179.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001179.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001179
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
source_script: pipeline/manual/05001179.py
model_file: models/oregon/multnomah/models-by-gers/e210cee7-9559-43f6-bc51-02e2896b91f2.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68158057999999
  lat: 45.51087018
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000024928daca1ab5ec080e2b66c63c1464086c613419cab5ec0100533a660c1464016e357079bab5ec0c62c205965c146407e0e3d73a0ab5ec0360aa41f68c1464024928daca1ab5ec080e2b66c63c14640
  bbox:
  - -122.6817428
  - 45.510762
  - -122.6813372
  - 45.5109901
  index_anchor_offset_m: 3.23
---

# 05001179 — Harrison Court Apartments

1834 SW 5th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e210cee7-9559-43f6-bc51-02e2896b91f2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001179.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- T
- e
- x
- t
-  
- p
- l
- a
- n
-  
- d
- i
- m
- s
-  
- g
- a
- r
- b
- l
- e
- d
-  
- i
- n
-  
- s
- c
- a
- n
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
- a
- t
- i
- o
-  
- m
- a
- t
- c
- h
- e
- s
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

**05001179 Harrison Court Apartments - manual model review**

Status: publishable
GERS: e210cee7-9559-43f6-bc51-02e2896b91f2
Script: pipeline/manual/05001179.py
Packet: models/oregon/by-gers/e210cee7-9559-43f6-bc51-02e2896b91f2/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 3-story wood weatherboard Colonial Revival apartments, flat wide bracketed eaves, west symmetrical recessed entry pilasters/modillion cornice, belt course, fire escape, south secondary entry.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Text plan dims garbled in scan; footprint ratio matches photos.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
