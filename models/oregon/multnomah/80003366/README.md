---
nrhp_ref: '80003366'
nrhp_refs_all:
- '80003366'
name: Harlow Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 720--738 NW Glisan St.
gers_id: 23f83b65-71a6-4d9f-9c02-13f65bcbe5e7
status: finished
publishable: true
held_reason: null
lon: -122.67786956
lat: 45.526444839999996
eave_height_m: 12.2
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003366.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003366.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003366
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
source_script: pipeline/manual/80003366.py
model_file: models/oregon/multnomah/models-by-gers/23f83b65-71a6-4d9f-9c02-13f65bcbe5e7.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67786956
  lat: 45.526444839999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008d85d7e45fab5ec0abf70ac160c34640101fd8f15fab5ec0f0abcd5a65c3464067800bb265ab5ec0d83bed3a65c34640ae4676a565ab5ec093872aa160c346408d85d7e45fab5ec0abf70ac160c34640
  bbox:
  - -122.678082
  - 45.5263864
  - -122.6777279
  - 45.5265306
  index_anchor_offset_m: 3.15
---

# 80003366 — Harlow Block

720--738 NW Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `23f83b65-71a6-4d9f-9c02-13f65bcbe5e7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003366.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Q
- u
- e
- u
- e
-  
- h
- e
- i
- g
- h
- t
- /
- f
- l
- o
- o
- r
- s
-  
- c
- o
- n
- t
- r
- a
- d
- i
- c
- t
-  
- n
- o
- m
- i
- n
- a
- t
- i
- o
- n
- /
- p
- h
- o
- t
- o
- s
- ;
-  
- m
- o
- d
- e
- l
- l
- e
- d
-  
- 3
-  
- s
- t
- o
- r
- i
- e
- s
-  
- ~
- 1
- 3
- m
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003366 Harlow Block - manual model review**

Status: publishable
GERS: 23f83b65-71a6-4d9f-9c02-13f65bcbe5e7
Script: pipeline/manual/80003366.py
Packet: models/oregon/by-gers/23f83b65-71a6-4d9f-9c02-13f65bcbe5e7/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 3-story Italianate brick (queue 1 floor/5m wrong), north 5 shops cast-iron, arcuated upper windows hoodmolds/belts, crowning cornice, triangular crest over hotel entry, west fire escape.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Queue height/floors contradict nomination/photos; modelled 3 stories ~13m.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
