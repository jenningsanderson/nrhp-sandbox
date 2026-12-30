---
nrhp_ref: '87000307'
nrhp_refs_all:
- '87000307'
name: Durham--Jacobs House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2138 S.W. Salmon St.
gers_id: 9116f9cb-4a33-44e5-9982-e3d8697b7d88
status: finished
publishable: true
held_reason: null
lon: -122.69515905714286
lat: 45.52078367142857
eave_height_m: 7.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000307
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
source_script: pipeline/manual/87000307.py
model_file: models/oregon/multnomah/models-by-gers/9116f9cb-4a33-44e5-9982-e3d8697b7d88.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69515905714286
  lat: 45.52078367142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000015000000191d90847dac5ec0cc834fceabc2464042debc827eac5ec0c636a968acc24640d783ee377fac5ec00e1df11aaac2464030cc53677fac5ec091cdfa39aac246408987e6f07fac5ec056e99381a8c246407dc5bf747fac5ec045509033a8c24640b3c178bc7fac5ec00a809653a7c2464096dfb3bf7dac5ec0469e7f16a6c24640cc3a2d897dac5ec004c35ecda6c246406730a1dd7cac5ec06f795160a6c246404fa9b7ab7cac5ec0816e79f6a6c24640089e31827cac5ec0febd6fd7a6c24640a34bee667cac5ec08dd47b2aa7c246402672c1197cac5ec0feeb81fba6c2464073f8ffcc7bac5ec03fef7cf5a7c246402672c1197cac5ec03918a023a8c2464097ba75487bac5ec0731074b4aac24640ba00eabc7cac5ec07f5cd19cabc24640732376b77cac5ec08a94c1acabc24640fba7c06e7dac5ec05b9a5b21acc24640191d90847dac5ec0cc834fceabc24640
  bbox:
  - -122.6953089
  - 45.5206936
  - -122.6950246
  - 45.5208865
  index_anchor_offset_m: 1.39
---

# 87000307 — Durham--Jacobs House

2138 S.W. Salmon St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9116f9cb-4a33-44e5-9982-e3d8697b7d88`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000307.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- G
- a
- r
- a
- g
- e
-  
- (
- M
- i
- s
- s
- i
- o
- n
-  
- g
- a
- b
- l
- e
- )
-  
- n
- o
- t
-  
- i
- n
-  
- h
- o
- u
- s
- e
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
- ,
-  
- o
- m
- i
- t
- t
- e
- d
- ;
-  
- c
- o
- m
- p
- l
- e
- x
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
- b
- y
-  
- e
- x
- t
- r
- u
- s
- i
- o
- n
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000307 Durham--Jacobs House - manual model review**

Status: publishable
GERS: 9116f9cb-4a33-44e5-9982-e3d8697b7d88
Script: pipeline/manual/87000307.py
Packet: models/oregon/by-gers/9116f9cb-4a33-44e5-9982-e3d8697b7d88/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 3-story wood frame, raised brick basement, hip roof projecting gables, north wrap porch + balcony Tuscan pairs, west entry arched stained glass, east 2-story bay, dentil eaves, brick chimney.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Garage (Mission gable) not in house footprint, omitted; complex footprint simplified by extrusion.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
