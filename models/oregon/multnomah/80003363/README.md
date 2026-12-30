---
nrhp_ref: '80003363'
nrhp_refs_all:
- '80003363'
name: Dekum, The
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 519 SW 3rd St.
gers_id: 0c5dd042-4204-4cb8-9b90-e5106f7010c0
status: finished
publishable: true
held_reason: null
lon: -122.67532108
lat: 45.51945968
eave_height_m: 36.5
total_height_m: 38.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003363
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
source_script: pipeline/manual/80003363.py
model_file: models/oregon/multnomah/models-by-gers/0c5dd042-4204-4cb8-9b90-e5106f7010c0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67532108
  lat: 45.51945968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000011cbc1c73bab5ec0ea14f5937bc246407f68e6c935ab5ec0d4b0845a78c24640338f577b33ab5ec0d67db6c480c24640fa91c77839ab5ec081a1fdfe83c2464011cbc1c73bab5ec0ea14f5937bc24640
  bbox:
  - -122.6755237
  - 45.5192979
  - -122.6750172
  - 45.5196532
  index_anchor_offset_m: 4.32
---

# 80003363 — Dekum, The

519 SW 3rd St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0c5dd042-4204-4cb8-9b90-e5106f7010c0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003363.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- L
- i
- g
- h
- t
-  
- w
- e
- l
- l
- /
- s
- k
- y
- l
- i
- g
- h
- t
-  
- i
- n
- t
- e
- r
- i
- o
- r
-  
- n
- o
- t
-  
- m
- o
- d
- e
- l
- l
- e
- d
- ;
-  
- b
- a
- y
-  
- c
- o
- u
- n
- t
-  
- f
- r
- o
- m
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

**80003363 Dekum, The - manual model review**

Status: publishable
GERS: 0c5dd042-4204-4cb8-9b90-e5106f7010c0
Script: pipeline/manual/80003363.py
Packet: models/oregon/by-gers/0c5dd042-4204-4cb8-9b90-e5106f7010c0/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 100x100ft 8-story Richardsonian Romanesque, stone rusticated arched base, brick upper tall arched bays, smaller top-floor windows, heavy cornice; footprint matches quarter block.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Light well/skylight interior not modelled; bay count from photos.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
