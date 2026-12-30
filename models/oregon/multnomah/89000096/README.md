---
nrhp_ref: '89000096'
nrhp_refs_all:
- '89000096'
name: Douglas Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3525--41 SE Hawthorne
gers_id: 95f2326c-9622-4e25-bb25-a9729b980f12
status: finished
publishable: true
held_reason: null
lon: -122.6279369
lat: 45.5122596
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000096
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
source_script: pipeline/manual/89000096.py
model_file: models/oregon/multnomah/models-by-gers/95f2326c-9622-4e25-bb25-a9729b980f12.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000096 — Douglas Building

3525--41 SE Hawthorne, Portland, Multnomah County, Oregon.

Status **finished**. GERS `95f2326c-9622-4e25-bb25-a9729b980f12`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000096.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- o
- r
- t
- h
- /
- r
- e
- a
- r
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
- s
-  
- u
- n
- d
- o
- c
- u
- m
- e
- n
- t
- e
- d
-  
- i
- n
-  
- p
- h
- o
- t
- o
- s
- ;
-  
- r
- e
- g
- u
- l
- a
- r
-  
- r
- h
- y
- t
- h
- m
-  
- a
- s
- s
- u
- m
- e
- d
-  
- a
- n
- d
-  
- l
- a
- b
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

**89000096 Douglas Building - manual model review**

Status: publishable
GERS: 95f2326c-9622-4e25-bb25-a9729b980f12
Script: pipeline/manual/89000096.py
Packet: models/oregon/by-gers/95f2326c-9622-4e25-bb25-a9729b980f12/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 2-story red combed brick, flat parapet, south 5 shops, central projecting entry with pedimented parapet + sunburst, paired upper sash, dentilled frieze, concrete quoins/panels.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
North/rear elevations undocumented in photos; regular rhythm assumed and labelled.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
