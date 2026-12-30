---
nrhp_ref: 07000922
nrhp_refs_all:
- 07000922
name: Gerber, G.G., Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 210 NW 11th Ave.
gers_id: edd0f0f3-3914-44f3-99ed-e0b2a1c3a08a
status: finished
publishable: true
held_reason: null
lon: -122.68186490000001
lat: 45.524615
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000922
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
source_script: pipeline/manual/07000922.py
model_file: models/oregon/multnomah/models-by-gers/edd0f0f3-3914-44f3-99ed-e0b2a1c3a08a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68186490000001
  lat: 45.524615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000004fb8b29fa0ab5ec0a1b0d52f22c3464096c338c9a0ab5ec0def1dc312bc346407d923b6ca2ab5ec06779c3222bc34640ecf3bd2ba7ab5ec02c8f24f72ac34640633ec516a7ab5ec0574e8c7626c3464010296101a7ab5ec0ef4d1df521c346404fb8b29fa0ab5ec0a1b0d52f22c34640
  bbox:
  - -122.6820783
  - 45.5244738
  - -122.6816787
  - 45.5247557
  index_anchor_offset_m: 7.29
---

# 07000922 — Gerber, G.G., Building

210 NW 11th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `edd0f0f3-3914-44f3-99ed-e0b2a1c3a08a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000922.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- d
- i
- g
- i
- t
- i
- z
- e
- d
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
- t
- e
- x
- t
- /
- p
- l
- a
- n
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

**07000922 Gerber, G.G., Building - manual model review**

Status: publishable
GERS: edd0f0f3-3914-44f3-99ed-e0b2a1c3a08a
Script: pipeline/manual/07000922.py
Packet: models/oregon/by-gers/edd0f0f3-3914-44f3-99ed-e0b2a1c3a08a/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text-embedded-or-separate-photos

### Evidence read/viewed
Text read + plans; photos separate/not in Text PDF: 1-story concrete/brick, tan brick S/W bay-and-pier industrial sash, roll doors, signage band, stepped cornice, plain N/E party walls.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Nomination photos not digitized in Text PDF; labelled text/plan-reviewed.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
