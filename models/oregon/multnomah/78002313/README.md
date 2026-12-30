---
nrhp_ref: '78002313'
nrhp_refs_all:
- '78002313'
name: Elks Temple
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 614 SW 11th Ave.
gers_id: 8344cf49-a7dd-4ed7-9c8e-c1c98ef4ef85
status: finished
publishable: true
held_reason: null
lon: -122.68259219999999
lat: 45.52056323333333
eave_height_m: 34.5
total_height_m: 37.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002313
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
source_script: pipeline/manual/78002313.py
model_file: models/oregon/multnomah/models-by-gers/8344cf49-a7dd-4ed7-9c8e-c1c98ef4ef85.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68259219999999
  lat: 45.52056323333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000007f5882cadab5ec06745d4449fc246402c781be5aaab5ec08c8cc4baa7c246409a8e4afbb0ab5ec0b42d14faaac2464040a20914b1ab5ec0559ba49eaac24640744d373fb4ab5ec055acd0f69ec24640c174b570b4ab5ec02c47c8409ec24640a140e955aeab5ec04667f4fe9ac24640cb4c69fdadab5ec0dac46e449cc2464007f5882cadab5ec06745d4449fc24640
  bbox:
  - -122.6828882
  - 45.5203551
  - -122.6823056
  - 45.5208428
  index_anchor_offset_m: 5.69
---

# 78002313 — Elks Temple

614 SW 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8344cf49-a7dd-4ed7-9c8e-c1c98ef4ef85`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002313.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- A
- e
- d
- i
- c
- u
- l
- e
-  
- p
- e
- d
- i
- m
- e
- n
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
- ;
-  
- L
- -
- s
- h
- a
- p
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
- e
- x
- t
- r
- u
- d
- e
- d
-  
- a
- s
- -
- i
- s
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002313 Elks Temple - manual model review**

Status: publishable
GERS: 8344cf49-a7dd-4ed7-9c8e-c1c98ef4ef85
Script: pipeline/manual/78002313.py
Packet: models/oregon/by-gers/8344cf49-a7dd-4ed7-9c8e-c1c98ef4ef85/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: terra-cotta Renaissance temple, 100x150ft lot, tall aedicule windows floors 3-4, square mezzanine/5th, Doric entrance loggia west, balustrade balcony, modillion cornice.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Aedicule pediments simplified; L-shaped footprint extruded as-is.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
