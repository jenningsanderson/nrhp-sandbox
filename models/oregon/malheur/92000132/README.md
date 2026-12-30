---
nrhp_ref: '92000132'
nrhp_refs_all:
- '92000132'
name: First Bank of Vale
state: oregon
county: Malheur
county_slug: malheur
city: Vale
address: 148 Main St. S.
gers_id: 47a389af-971e-4e46-bc2b-f16fb0643068
status: finished
publishable: true
held_reason: null
lon: -117.23985478
lat: 43.9814792
eave_height_m: 7.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000132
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
source_script: pipeline/manual/92000132.py
model_file: models/oregon/malheur/models-by-gers/47a389af-971e-4e46-bc2b-f16fb0643068.gltf
index: models/oregon/malheur/index.yaml
anchor:
  lon: -117.23985478
  lat: 43.9814792
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d1c88c5c5c4f5dc072e71d02a2fd4540ef2653605c4f5dc00dfad2db9ffd45401041d5e8554f5dc031467fc39ffd4540f2e20ee5554f5dc09533cae9a1fd4540d1c88c5c5c4f5dc072e71d02a2fd4540
  bbox:
  - -117.2400132
  - 43.9814381
  - -117.2396176
  - 43.9815066
  index_anchor_offset_m: 3.25
---

# 92000132 — First Bank of Vale

148 Main St. S., Vale, Malheur County, Oregon.

Status **finished**. GERS `47a389af-971e-4e46-bc2b-f16fb0643068`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000132.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- o
- r
- t
- h
-  
- s
- i
- d
- e
-  
- o
- b
- s
- c
- u
- r
- e
- d
-  
- b
- y
-  
- n
- e
- i
- g
- h
- b
- o
- u
- r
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
- l
- a
- b
- e
- l
- l
- e
- d
-  
- n
- o
- n
- -
- h
- i
- s
- t
- o
- r
- i
- c
-  
- i
- n
-  
- e
- v
- i
- d
- e
- n
- c
- e
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000132 First Bank of Vale - manual model review**

Status: publishable
GERS: 47a389af-971e-4e46-bc2b-f16fb0643068
Script: pipeline/manual/92000132.py
Packet: models/oregon/by-gers/47a389af-971e-4e46-bc2b-f16fb0643068/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 1901 2-story native sandstone 22x40ft Richardsonian Romanesque, west arched plate windows/door stained lunettes, upper sash granite lintels, 4 chimneys; rear 1980 cinderblock 22x60ft addition in footprint, modelled lower/plainer.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
North side obscured by neighbour; rear addition labelled non-historic in evidence.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
