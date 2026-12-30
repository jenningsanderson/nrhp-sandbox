---
nrhp_ref: '97000580'
nrhp_refs_all:
- '97000580'
name: Genoa Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2832 SE. Belmont St.
gers_id: 2aee215c-1704-4d5c-9cb4-e0a056126198
status: finished
publishable: true
held_reason: null
lon: -122.6363591
lat: 45.516291339999995
eave_height_m: 4.6
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000580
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
source_script: pipeline/manual/97000580.py
model_file: models/oregon/multnomah/models-by-gers/2aee215c-1704-4d5c-9cb4-e0a056126198.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6363591
  lat: 45.516291339999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000000b81b79bbba85ec012d3cfe517c24640f33ee99fbba85ec0082351c312c246405aa038dbb7a85ec0f6e571bd12c2464072e206d7b7a85ec00096f0df17c246400b81b79bbba85ec012d3cfe517c24640
  bbox:
  - -122.6364517
  - 45.5161969
  - -122.6362207
  - 45.5163543
  index_anchor_offset_m: 2.49
---

# 97000580 — Genoa Building

2832 SE. Belmont St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `2aee215c-1704-4d5c-9cb4-e0a056126198`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000580.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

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
- 8
- x
- 1
- 7
- .
- 4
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
- 6
- 0
- x
- 6
- 0
- f
- t
-  
- (
- 1
- 8
- .
- 3
- m
- )
-  
- c
- l
- o
- s
- e
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000580 Genoa Building - manual model review**

Status: publishable
GERS: 2aee215c-1704-4d5c-9cb4-e0a056126198
Script: pipeline/manual/97000580.py
Packet: models/oregon/by-gers/2aee215c-1704-4d5c-9cb4-e0a056126198/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 60x60ft 1-story brick Mediterranean, red tile pent roof N/E over flat roof, soldier frieze, plate storefronts, tile bulkheads, corner diagonal entrance.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Footprint 18x17.4m vs text 60x60ft (18.3m) close.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
