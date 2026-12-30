---
nrhp_ref: '100007455'
nrhp_refs_all:
- '100007455'
name: Dean’s Beauty Salon and Barber Shop
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 213-215 NE Hancock St.
gers_id: a5631b3b-056f-4895-a5e5-70e11aa9446f
status: finished
publishable: true
held_reason: null
lon: -122.66334526
lat: 45.536646239999996
eave_height_m: 3.7
total_height_m: 3.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007455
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
source_script: pipeline/manual/100007455.py
model_file: models/oregon/multnomah/models-by-gers/a5631b3b-056f-4895-a5e5-70e11aa9446f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66334526
  lat: 45.536646239999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000094cd661f75aa5ec0d4ff8359b2c446401d6c562275aa5ec06be56f8caec44640cba4e1ef72aa5ec018e71489aec446400d665ded72aa5ec081012956b2c4464094cd661f75aa5ec0d4ff8359b2c44640
  bbox:
  - -122.6633993
  - 45.5365764
  - -122.6632646
  - 45.5366928
  index_anchor_offset_m: 1.66
---

# 100007455 — Dean’s Beauty Salon and Barber Shop

213-215 NE Hancock St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a5631b3b-056f-4895-a5e5-70e11aa9446f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100007455.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- E
- a
- s
- t
-  
- s
- l
- o
- p
- e
- d
-  
- g
- l
- a
- z
- i
- n
- g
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
- v
- e
- r
- t
- i
- c
- a
- l
- ;
-  
- t
- r
- a
- n
- s
- o
- m
-  
- A
- C
-  
- u
- n
- i
- t
- s
-  
- o
- m
- i
- t
- t
- e
- d
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100007455 Dean’s Beauty Salon and Barber Shop - manual model review**

Status: publishable
GERS: a5631b3b-056f-4895-a5e5-70e11aa9446f
Script: pipeline/manual/100007455.py
Packet: models/oregon/by-gers/a5631b3b-056f-4895-a5e5-70e11aa9446f/metadata.json + model.gltf
Renders: render1, render2, render3
Source: substitute-nomination

### Evidence read/viewed
Substitute nomination (Portland efiles; NPS not digitized) read + photos viewed: 1-story 1956 rectangular, Roman brick south facade, flat roof low parapet, two doors, plate-glass ribbon, east inset sloped windows with planter, blade sign, tilt-up concrete sides.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
East sloped glazing modelled vertical; transom AC units omitted.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
