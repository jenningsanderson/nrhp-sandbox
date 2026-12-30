---
nrhp_ref: '93000023'
nrhp_refs_all:
- '93000023'
name: Hancock Street Fourplex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1414 NE. Hancock St.
gers_id: c488fd24-8201-48bf-b252-57963ccf68e3
status: finished
publishable: true
held_reason: null
lon: -122.65110886
lat: 45.536281759999994
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000023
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
source_script: pipeline/manual/93000023.py
model_file: models/oregon/multnomah/models-by-gers/c488fd24-8201-48bf-b252-57963ccf68e3.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65110886
  lat: 45.536281759999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000072ab7bbfaca95ec06327bc04a7c44640606e9cb9aca95ec0a71485a7a1c4464091e4034caaa95ec024928daca1c44640a321e351aaa95ec0e0a4c409a7c4464072ab7bbfaca95ec06327bc04a7c44640
  bbox:
  - -122.6511687
  - 45.5361833
  - -122.6510191
  - 45.5363476
  index_anchor_offset_m: 2.14
---

# 93000023 — Hancock Street Fourplex

1414 NE. Hancock St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c488fd24-8201-48bf-b252-57963ccf68e3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000023.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- R
- o
- l
- l
- e
- d
-  
- t
- h
- a
- t
- c
- h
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
- ;
-  
- s
- h
- u
- t
- t
- e
- r
- s
-  
- c
- r
- e
- s
- c
- e
- n
- t
-  
- c
- u
- t
- o
- u
- t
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

**93000023 Hancock Street Fourplex - manual model review**

Status: publishable
GERS: c488fd24-8201-48bf-b252-57963ccf68e3
Script: pipeline/manual/93000023.py
Packet: models/oregon/by-gers/c488fd24-8201-48bf-b252-57963ccf68e3/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 2-story English Cottage, stucco ground / combed cedar shingle upper, multi-gable rolled eaves, eyebrow dormers, centre porch swept hood, brick end chimneys, cross gable rear.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Rolled thatch eaves approximated; shutters crescent cutouts omitted.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
