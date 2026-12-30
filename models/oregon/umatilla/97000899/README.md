---
nrhp_ref: '97000899'
nrhp_refs_all:
- '97000899'
name: Echo City Hall
state: oregon
county: Umatilla
county_slug: umatilla
city: Echo
address: 20 S. Bonanza St.
gers_id: 98bbfbc3-6532-45c2-879f-25450976bb39
status: finished
publishable: true
held_reason: null
lon: -119.19532706
lat: 45.7418238
eave_height_m: 7.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000899
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''type'': ''dimension-variance'', ''queueDimsM'': ''15.3x27.3'', ''textDimsFt'':
    ''50x80''}'
  gaps_count: null
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/97000899.py
model_file: models/oregon/umatilla/models-by-gers/98bbfbc3-6532-45c2-879f-25450976bb39.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -119.19532706
  lat: 45.7418238
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006ce7a0f07ecc5dc0bd152e50f7de4640ed8b3a2982cc5dc03a933655f7de46409488f02f82cc5dc09d5d633cefde46404884ebf67ecc5dc020e05a37efde46406ce7a0f07ecc5dc0bd152e50f7de4640
  bbox:
  - -119.195446
  - 45.7416753
  - -119.1952478
  - 45.741923
  index_anchor_offset_m: 3.14
---

# 97000899 — Echo City Hall

20 S. Bonanza St., Echo, Umatilla County, Oregon.

Status **finished**. GERS `98bbfbc3-6532-45c2-879f-25450976bb39`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000899.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'type': 'dimension-variance', 'queueDimsM': '15.3x27.3', 'textDimsFt': '50x80'}

## Gaps

- F
- o
- o
- t
- p
- r
- i
- n
- t
-  
- 1
- 5
- .
- 3
- x
- 2
- 7
- .
- 3
- m
-  
- v
- s
-  
- t
- e
- x
- t
-  
- 5
- 0
- x
- 8
- 0
- f
- t
-  
- -
-  
- s
- l
- i
- g
- h
- t
- l
- y
-  
- l
- o
- n
- g
- ,
-  
- n
- o
- t
- e
- d
- ;
-  
- t
- o
- w
- e
- r
-  
- c
- o
- r
- n
- e
- r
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

**97000899 Echo City Hall - manual model review**

Status: publishable
GERS: 98bbfbc3-6532-45c2-879f-25450976bb39
Script: pipeline/manual/97000899.py
Packet: models/oregon/by-gers/98bbfbc3-6532-45c2-879f-25450976bb39/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 50x80ft 2-story cast concrete, hip roof, corner bell tower pyramidal, bracketed cornice + square parapets, rusticated arched entrances E/S, west blind auditorium wall.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Footprint 15.3x27.3m vs text 50x80ft - slightly long, noted; tower corner from photos.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: {"type": "dimension-variance", "queueDimsM": "15.3x27.3", "textDimsFt": "50x80"}

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
