---
nrhp_ref: '15000373'
nrhp_refs_all:
- '15000373'
name: First National Bank of Bandon
state: oregon
county: Coos
county_slug: coos
city: Bandon
address: 112 2nd St., SE.
gers_id: 54a67c78-7bd5-4ee6-a7f2-706035d42d13
status: finished
publishable: true
held_reason: null
lon: -124.41447141666667
lat: 43.11886810000001
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000373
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
source_script: pipeline/manual/15000373.py
model_file: models/oregon/coos/models-by-gers/54a67c78-7bd5-4ee6-a7f2-706035d42d13.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.41447141666667
  lat: 43.11886810000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000c1b865d1851a5fc026efd23c368f4540c8783991851a5fc0d05499733a8f45406df65157881a5fc006685bcd3a8f4540eae687b6881a5fc080ca4285348f45400fc9daf0851a5fc04bb7802b348f4540c1b865d1851a5fc026efd23c368f4540
  bbox:
  - -124.4145943
  - 43.1187796
  - -124.4144023
  - 43.118982
  index_anchor_offset_m: 4.71
---

# 15000373 — First National Bank of Bandon

112 2nd St., SE., Bandon, Coos County, Oregon.

Status **finished**. GERS `54a67c78-7bd5-4ee6-a7f2-706035d42d13`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000373.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- P
- h
- o
- t
- o
- s
-  
- P
- D
- F
-  
- p
- l
- a
- c
- e
- h
- o
- l
- d
- e
- r
- ;
-  
- p
- h
- o
- t
- o
- s
-  
- e
- m
- b
- e
- d
- d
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
-  
- v
- i
- e
- w
- e
- d
- .
-  
- P
- a
- r
- t
- y
-  
- w
- a
- l
- l
- s
-  
- p
- l
- a
- i
- n
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**15000373 First National Bank of Bandon - manual model review**

Status: publishable
GERS: 54a67c78-7bd5-4ee6-a7f2-706035d42d13
Script: pipeline/manual/15000373.py
Packet: models/oregon/by-gers/54a67c78-7bd5-4ee6-a7f2-706035d42d13/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text-embedded-or-separate-photos

### Evidence read/viewed
Text + embedded photos: 72x42.5ft 2-story poured concrete Neoclassical, north temple front 3 bays 4 Ionic columns, paired upper, display lower, entablature + balustrade, shallow front gable behind.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Photos PDF placeholder; photos embedded in Text PDF viewed. Party walls plain.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
