---
nrhp_ref: '78002316'
nrhp_refs_all:
- '78002316'
name: Heusner, George F., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 333 NW 20th Ave.
gers_id: 3bb46f09-7604-4a01-9ff6-73a90b06a662
status: finished
publishable: true
held_reason: null
lon: -122.69268409473685
lat: 45.525477
eave_height_m: 7.2
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002316.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002316.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002316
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
source_script: pipeline/manual/78002316.py
model_file: models/oregon/multnomah/models-by-gers/3bb46f09-7604-4a01-9ff6-73a90b06a662.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69268409473685
  lat: 45.525477
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001300000028e5ff9f54ac5ec00c3444ba44c34640df43d32357ac5ec0e9b985ae44c3464021054f2157ac5ec08a41bb9e43c3464092eba69457ac5ec0a283899a43c346402794748357ac5ec0f7efb03f3fc346402ee7525c55ac5ec0f7efb03f3fc34640e1945e4054ac5ec00a61dadc3dc34640cf43126253ac5ec027744d373fc34640588341e353ac5ec0805df2e43fc346400bb8e7f953ac5ec0aebb79aa43c346408e68f11854ac5ec0aebb79aa43c346401607e11b54ac5ec0192ab5cd43c34640d545651e54ac5ec06c5622f543c34640763d2c2f54ac5ec0a840c12044c346409fd3e24254ac5ec013affc4344c34640ab22dc6454ac5ec066db696b44c34640ed116a8654ac5ec0adcfe68244c3464028e5ff9f54ac5ec0958d188744c3464028e5ff9f54ac5ec00c3444ba44c34640
  bbox:
  - -122.6928455
  - 45.5253254
  - -122.6925893
  - 45.5255349
  index_anchor_offset_m: 5.29
---

# 78002316 — Heusner, George F., House

333 NW 20th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3bb46f09-7604-4a01-9ff6-73a90b06a662`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002316.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- T
- u
- r
- r
- e
- t
-  
- c
- u
- r
- v
- e
-  
- i
- n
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
- p
- t
- s
- ;
-  
- t
- o
- w
- e
- r
-  
- o
- v
- e
- r
- l
- a
- y
-  
- a
- p
- p
- r
- o
- x
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002316 Heusner, George F., House - manual model review**

Status: publishable
GERS: 3bb46f09-7604-4a01-9ff6-73a90b06a662
Script: pipeline/manual/78002316.py
Packet: models/oregon/by-gers/3bb46f09-7604-4a01-9ff6-73a90b06a662/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 2.5-story Queen Anne Shingle hip-gabled, cross gable east eye-brow dormer, NE turret conical, veranda stone supports wraps south, clapboard/shingle, stone chimneys.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Turret curve in footprint pts; tower overlay approx.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
