---
nrhp_ref: '06000570'
nrhp_refs_all:
- '06000570'
name: Deidrich Building
state: oregon
county: Marion
county_slug: marion
city: Stayton
address: 195 N. Third Ave.
gers_id: 71d134c6-d806-4b81-af95-5d02468b5694
status: held
publishable: false
held_reason: 'Footprint 1488m2 vs nomination 50x99ft (~460m2): merged/oversize polygon, model rooted at
  text dimensions in NE portion only'
lon: -122.7925547
lat: 44.796205
eave_height_m: 7.4
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000570
quality:
  verdict: held
  held_reason: 'Footprint 1488m2 vs nomination 50x99ft (~460m2): merged/oversize polygon, model rooted
    at text dimensions in NE portion only'
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: '{''type'': ''oversize-merged-footprint'', ''queueAreaM2'': 1488, ''textDimsFt'':
    ''50x99'', ''textAreaM2'': 460}'
  gaps_count: null
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/06000570.py
model_file: models/oregon/marion/models-by-gers/71d134c6-d806-4b81-af95-5d02468b5694.gltf
index: models/oregon/marion/index.yaml
---

# 06000570 — Deidrich Building

195 N. Third Ave., Stayton, Marion County, Oregon.

Status **held** — held: Footprint 1488m2 vs nomination 50x99ft (~460m2): merged/oversize polygon, model rooted at text dimensions in NE portion only. GERS `71d134c6-d806-4b81-af95-5d02468b5694`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000570.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

{'type': 'oversize-merged-footprint', 'queueAreaM2': 1488, 'textDimsFt': '50x99', 'textAreaM2': 460}

## Gaps

- H
- E
- L
- D
- :
-  
- q
- u
- e
- u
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
-  
- 3
- 2
- .
- 8
- x
- 4
- 5
- .
- 5
- m
- /
- 1
- 4
- 8
- 8
- m
- 2
-  
- i
- s
-  
- ~
- 3
- x
-  
- t
- e
- x
- t
-  
- 5
- 0
- x
- 9
- 9
- f
- t
- /
- 4
- 6
- 0
- m
- 2
-  
- -
-  
- m
- e
- r
- g
- e
- d
- /
- o
- v
- e
- r
- s
- i
- z
- e
- ;
-  
- h
- i
- s
- t
- o
- r
- i
- c
-  
- b
- l
- o
- c
- k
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
- a
- t
-  
- t
- e
- x
- t
-  
- d
- i
- m
- s
-  
- i
- n
-  
- N
- E
-  
- p
- o
- r
- t
- i
- o
- n
- ,
-  
- d
- o
-  
- n
- o
- t
-  
- p
- u
- b
- l
- i
- s
- h
-  
- a
- s
-  
- s
- i
- t
- e
- d
-  
- u
- n
- t
- i
- l
-  
- r
- e
- m
- a
- t
- c
- h
- .

## Judge / review summary

_No judge/review summary recorded in index.yaml; see the review notes below._

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06000570 Deidrich Building - manual model review**

Status: HELD for rematch
GERS: 71d134c6-d806-4b81-af95-5d02468b5694
Script: pipeline/manual/06000570.py
Packet: models/oregon/by-gers/71d134c6-d806-4b81-af95-5d02468b5694/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 1912 2-story rusticated concrete-block, 50x99ft, castellated parapet, molded entablature, rock-face block front/side, large storefronts, upper windows with lintels/keystones.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features, confirmed held demotion; render3.

### Gaps / held
HELD: queue footprint 32.8x45.5m/1488m2 is ~3x text 50x99ft/460m2 - merged/oversize; historic block modelled at text dims in NE portion, do not publish as sited until rematch.
Held reason: Footprint 1488m2 vs nomination 50x99ft (~460m2): merged/oversize polygon, model rooted at text dimensions in NE portion only
Footprint mismatch: {"type": "oversize-merged-footprint", "queueAreaM2": 1488, "textDimsFt": "50x99", "textAreaM2": 460}

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
