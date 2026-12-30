---
nrhp_ref: '89000059'
nrhp_refs_all:
- '89000059'
name: Electric Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 621 SW Alder St.
gers_id: 089db15e-763f-4b5a-b3e7-745321ee237f
status: finished
publishable: true
held_reason: null
lon: -122.67878546666667
lat: 45.52011545
eave_height_m: 31.5
total_height_m: 33.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000059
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
source_script: pipeline/manual/89000059.py
model_file: models/oregon/multnomah/models-by-gers/089db15e-763f-4b5a-b3e7-745321ee237f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67878546666667
  lat: 45.52011545
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000150ac7e26dab5ec0363cbd5296c24640b3d2a41474ab5ec08257cb9d99c246402f47d96c76ab5ec0e569aff490c246406dd38ed170ab5ec06a2629fa8dc24640917efb3a70ab5ec09a4ea1a98dc24640150ac7e26dab5ec0363cbd5296c24640
  bbox:
  - -122.6791031
  - 45.5199482
  - -122.6785819
  - 45.520313
  index_anchor_offset_m: 4.75
---

# 89000059 — Electric Building

621 SW Alder St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `089db15e-763f-4b5a-b3e7-745321ee237f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000059.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- C
- a
- r
- t
- o
- u
- c
- h
- e
-  
- o
- r
- n
- a
- m
- e
- n
- t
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
-  
- t
- o
-  
- c
- o
- r
- n
- i
- c
- e
-  
- b
- a
- n
- d
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000059 Electric Building - manual model review**

Status: publishable
GERS: 089db15e-763f-4b5a-b3e7-745321ee237f
Script: pipeline/manual/89000059.py
Packet: models/oregon/by-gers/089db15e-763f-4b5a-b3e7-745321ee237f/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 9-story, buff terra-cotta 2-story arched base, orange-brown brick shaft, corner paired + inner triple windows, cartouches, wide dentilled cornice, fire escapes, marquee.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Cartouche ornament simplified to cornice band.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
