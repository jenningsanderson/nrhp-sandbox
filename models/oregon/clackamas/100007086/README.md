---
nrhp_ref: '100007086'
nrhp_refs_all:
- '100007086'
name: Historic City Hall
state: oregon
county: Clackamas
county_slug: clackamas
city: West Linn
address: 22825 Willamette Dr.
gers_id: 7d783f88-5bb9-4d42-8259-eb85e91f03b1
status: finished
publishable: true
held_reason: null
lon: -122.61087896
lat: 45.36004814
eave_height_m: 8.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007086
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
source_script: pipeline/manual/100007086.py
model_file: models/oregon/clackamas/models-by-gers/7d783f88-5bb9-4d42-8259-eb85e91f03b1.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.61087896
  lat: 45.36004814
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001e11f86816a75ec07ebd0c1016ae4640b8fafbd618a75ec02ecc9df419ae4640ce4763fe1ba75ec06c802d0a16ae4640e15f048d19a75ec038efa42a12ae46401e11f86816a75ec07ebd0c1016ae4640
  bbox:
  - -122.6110836
  - 45.3599294
  - -122.6107428
  - 45.3601671
  index_anchor_offset_m: 2.68
---

# 100007086 — Historic City Hall

22825 Willamette Dr., West Linn, Clackamas County, Oregon.

Status **finished**. GERS `7d783f88-5bb9-4d42-8259-eb85e91f03b1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007086.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- F
- r
- o
- n
- t
-  
- e
- d
- g
- e
-  
- a
- s
- s
- i
- g
- n
- m
- e
- n
- t
-  
- f
- r
- o
- m
-  
- r
- o
- t
- a
- t
- e
- d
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
- a
- p
- p
- r
- o
- x
- ;
-  
- r
- e
- a
- r
-  
- a
- d
- d
- i
- t
- i
- o
- n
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
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007086 Historic City Hall - manual model review**

Status: publishable
GERS: 7d783f88-5bb9-4d42-8259-eb85e91f03b1
Script: pipeline/manual/100007086.py
Packet: models/oregon/by-gers/7d783f88-5bb9-4d42-8259-eb85e91f03b1/metadata.json + model.gltf
Renders: render1, render2, render3
Source: substitute-nomination

### Evidence read/viewed
Substitute nomination (West Linn; NPS not digitized) read + photos viewed: 1936 2-story dark red rug brick Flemish, flat parapet, north 3 storefront bays, upper arched casement groups fanlights, belt course, metope cornice, rear stucco addition.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Front edge assignment from rotated footprint approx; rear addition position approx.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
