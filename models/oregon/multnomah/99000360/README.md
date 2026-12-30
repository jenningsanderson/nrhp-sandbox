---
nrhp_ref: '99000360'
nrhp_refs_all:
- '99000360'
name: Davis Block
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 801-813 N. Russell St.
gers_id: 331c2fad-e2a4-4848-bf65-3efdef62c121
status: finished
publishable: true
held_reason: null
lon: -122.6748526
lat: 45.5411595
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000360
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
source_script: pipeline/manual/99000360.py
model_file: models/oregon/multnomah/models-by-gers/331c2fad-e2a4-4848-bf65-3efdef62c121.gltf
index: models/oregon/multnomah/index.yaml
---

# 99000360 — Davis Block

801-813 N. Russell St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `331c2fad-e2a4-4848-bf65-3efdef62c121`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000360.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- R
- e
- a
- r
- /
- w
- e
- s
- t
-  
- e
- l
- e
- v
- a
- t
- i
- o
- n
- s
-  
- p
- a
- r
- t
- l
- y
-  
- d
- o
- c
- u
- m
- e
- n
- t
- e
- d
- ;
-  
- w
- e
- s
- t
-  
- s
- o
- l
- i
- d
-  
- b
- r
- i
- c
- k
-  
- l
- e
- f
- t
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

**99000360 Davis Block - manual model review**

Status: publishable
GERS: 331c2fad-e2a4-4848-bf65-3efdef62c121
Script: pipeline/manual/99000360.py
Packet: models/oregon/by-gers/331c2fad-e2a4-4848-bf65-3efdef62c121/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Nomination text+photos: 2-story brick Romanesque Revival, 3-bay primary elevation, central paired round arches upper, cast-iron storefronts, dentil band, corbelled cornice; Albina side round-arch upper windows.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Rear/west elevations partly documented; west solid brick left plain.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
