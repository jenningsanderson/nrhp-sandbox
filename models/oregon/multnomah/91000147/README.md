---
nrhp_ref: '91000147'
nrhp_refs_all:
- '91000147'
name: Holman, Rufus C., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2116 SW. Montgomery Dr.
gers_id: 1826ccd6-da8d-446c-862f-aa41e59ed48f
status: finished
publishable: true
held_reason: null
lon: -122.69946530769231
lat: 45.51215518461538
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000147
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
source_script: pipeline/manual/91000147.py
model_file: models/oregon/multnomah/models-by-gers/1826ccd6-da8d-446c-862f-aa41e59ed48f.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69946530769231
  lat: 45.51215518461538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000095174ff3c4ac5ec0455e7b0b90c146400c170335c6ac5ec0e0089cb690c14640232823d3c6ac5ec052126d228ec14640bfb0a140c4ac5ec065b1a8e38cc14640e95d6166c4ac5ec02f42c2418cc146404983dbdac2ac5ec0a1a17f828bc146406da1759ec2ac5ec0172e066a8cc146405bc3561ac2ac5ec059935d1f8cc146405b0b0e8ac1ac5ec0cfbd874b8ec1464031105f81c3ac5ec0f8acc66d8fc14640ba974572c3ac5ec01650a8a78fc14640e3e2a8dcc4ac5ec039b0c16790c1464095174ff3c4ac5ec0455e7b0b90c14640
  bbox:
  - -122.6996353
  - 45.51207
  - -122.6993127
  - 45.5122288
  index_anchor_offset_m: 3.27
---

# 91000147 — Holman, Rufus C., House

2116 SW. Montgomery Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1826ccd6-da8d-446c-862f-aa41e59ed48f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000147.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- i
- n
- c
- l
- u
- d
- e
- s
-  
- v
- e
- r
- a
- n
- d
- a
- /
- g
- a
- r
- a
- g
- e
-  
- t
- e
- r
- r
- a
- c
- e
- ;
-  
- q
- u
- e
- u
- e
-  
- h
- e
- i
- g
- h
- t
-  
- 3
- .
- 1
- m
- /
- 1
-  
- f
- l
- o
- o
- r
-  
- w
- r
- o
- n
- g
- ,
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
- f
- r
- o
- m
-  
- t
- e
- x
- t
- /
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

**91000147 Holman, Rufus C., House - manual model review**

Status: publishable
GERS: 1826ccd6-da8d-446c-862f-aa41e59ed48f
Script: pipeline/manual/91000147.py
Packet: models/oregon/by-gers/1826ccd6-da8d-446c-862f-aa41e59ed48f/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 38x26.5ft 2.5-story Colonial stucco/shingle, side gable centre chimney, west veranda roman-doric, south arched entrance portico fanlight, quarter-round attic windows, garage under terrace.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Footprint includes veranda/garage terrace; queue height 3.1m/1 floor wrong, modelled from text/photos.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
