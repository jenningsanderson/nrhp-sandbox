---
nrhp_ref: '91001566'
nrhp_refs_all:
- '91001566'
name: Gamma Phi Beta Sorority House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1021 Hilyard St.
gers_id: f8df46c4-f8f7-4f9a-8f53-23dfe2d0e053
status: finished
publishable: true
held_reason: null
lon: -123.08166804117646
lat: 44.04869815294118
eave_height_m: 7.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001566.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001566.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001566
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
source_script: pipeline/manual/91001566.py
model_file: models/oregon/lane/models-by-gers/f8df46c4-f8f7-4f9a-8f53-23dfe2d0e053.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08166804117646
  lat: 44.04869815294118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000f561629838c55ec0753fa7203f064640051a6cea3cc55ec08c81751c3f064640a5fa29e93cc55ec08dcf64ff3c0646401021ae9c3dc55ec08dcf64ff3c064640b1016c9b3dc55ec05f0f817e3a06464058a599933cc55ec0b812cb773a06464005a73e903cc55ec0b3cb5c8539064640b26664903bc55ec0d7d58970380646401da78d8f3bc55ec0e4f90ca83706464096314ff836c55ec0617715ad37064640c0b0fcf936c55ec01ef2e0383a0646400729780a39c55ec05fb35c363a0646409be84e0b39c55ec02fb3be373c064640560042da35c55ec082b1193b3c064640b51f84db35c55ec0b648da8d3e0646402a02f79738c55ec0f809568b3e064640f561629838c55ec0753fa7203f064640
  bbox:
  - -123.0818855
  - 44.0485735
  - -123.0814119
  - 44.0488015
  index_anchor_offset_m: 6.37
---

# 91001566 — Gamma Phi Beta Sorority House

1021 Hilyard St., Eugene, Lane County, Oregon.

Status **finished**. GERS `f8df46c4-f8f7-4f9a-8f53-23dfe2d0e053`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001566.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- T
- o
- w
- e
- r
-  
- o
- c
- t
- a
- g
- o
- n
-  
- a
- p
- p
- r
- o
- x
- i
- m
- a
- t
- e
- d
-  
- s
- q
- u
- a
- r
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
- 6
- .
- 3
- m
-  
- t
- o
- o
-  
- l
- o
- w
-  
- f
- o
- r
-  
- 2
- .
- 5
-  
- s
- t
- o
- r
- i
- e
- s
- +
- t
- o
- w
- e
- r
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

**91001566 Gamma Phi Beta Sorority House - manual model review**

Status: publishable
GERS: f8df46c4-f8f7-4f9a-8f53-23dfe2d0e053
Script: pipeline/manual/91001566.py
Packet: models/oregon/by-gers/f8df46c4-f8f7-4f9a-8f53-23dfe2d0e053/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: Tudor Revival 2.5-story T-plan, brick first / stucco half-timber upper, octagonal tower Tudor arch conical roof, south terrace, complex gable/hip, 1959 wing in footprint.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Tower octagon approximated square; queue height 6.3m too low for 2.5 stories+tower, modelled from photos.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
