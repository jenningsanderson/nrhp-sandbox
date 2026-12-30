---
nrhp_ref: '100004606'
nrhp_refs_all:
- '100004606'
name: Fried-Durkheimer House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2177 SW Broadway Dr.
gers_id: d6b03cfc-b7d1-4992-8e13-078328acd2d0
status: finished
publishable: true
held_reason: null
lon: -122.68515919999999
lat: 45.507553566666665
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004606.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004606.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004606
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
source_script: pipeline/manual/100004606.py
model_file: models/oregon/multnomah/models-by-gers/d6b03cfc-b7d1-4992-8e13-078328acd2d0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68515919999999
  lat: 45.507553566666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000841a74f8daab5ec0a40fa7ddf9c0464001af850fdbab5ec047bdf1fff4c046405b17c8fdd8ab5ec0e886a6ecf4c046404adae8f7d8ab5ec0a663ce33f6c046403253ffc5d8ab5ec07ce42032f6c046402c3707bed8ab5ec0e64c24e2f7c0464032dd3532d9ab5ec0cf0a56e6f7c0464097016729d9ab5ec00318e0ccf9c04640841a74f8daab5ec0a40fa7ddf9c04640
  bbox:
  - -122.6852454
  - 45.5074745
  - -122.6851039
  - 45.5076253
  index_anchor_offset_m: 1.97
---

# 100004606 — Fried-Durkheimer House

2177 SW Broadway Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d6b03cfc-b7d1-4992-8e13-078328acd2d0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004606.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- p
- h
- o
- t
- o
- s
-  
- n
- o
- t
-  
- i
- n
-  
- T
- e
- x
- t
-  
- P
- D
- F
- ;
-  
- l
- a
- b
- e
- l
- l
- e
- d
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
- -
- d
- r
- a
- w
- i
- n
- g
- -
- r
- e
- v
- i
- e
- w
- e
- d
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100004606 Fried-Durkheimer House - manual model review**

Status: publishable
GERS: d6b03cfc-b7d1-4992-8e13-078328acd2d0
Script: pipeline/manual/100004606.py
Packet: models/oregon/by-gers/d6b03cfc-b7d1-4992-8e13-078328acd2d0/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text-embedded-or-separate-photos

### Evidence read/viewed
Text read; photos separate, elevation drawings in nomination viewed: 2-story Italianate wood, low hip bracketed cornice, polygonal bays N/W + tower bay E, segmental tall windows quoins, north entry porch.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Nomination photos not in Text PDF; labelled elevation-drawing-reviewed.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
