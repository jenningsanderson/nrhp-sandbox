---
nrhp_ref: '85001176'
nrhp_refs_all:
- '85001176'
name: Helm-Hout House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 844 SW 5th St.
gers_id: ccaa4455-2d01-4d0a-838c-4904897dbdff
status: finished
publishable: true
held_reason: null
lon: -123.26725212727273
lat: 44.55726753636364
eave_height_m: 6.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001176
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
source_script: pipeline/manual/85001176.py
model_file: models/oregon/benton/models-by-gers/ccaa4455-2d01-4d0a-838c-4904897dbdff.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.26725212727273
  lat: 44.55726753636364
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000005ec367461ad15ec041440f21534746408229b97919d15ec0827b54b25247464053a8b8bb18d15ec099558e7f55474640931b45d61ad15ec0c244cda156474640fea0890b1bd15ec039a979d8554746408d13baa61bd15ec0c8bf852b5647464004e8f7fd1bd15ec04ca4d9e154474640d47d00521bd15ec0c392bc84544746408dce9e701bd15ec0884cf91054474640934cf3331ad15ec08261af66534746405ec367461ad15ec041440f2153474640
  bbox:
  - -123.2673335
  - 44.5572112
  - -123.2671346
  - 44.5573313
  index_anchor_offset_m: 1.81
---

# 85001176 — Helm-Hout House

844 SW 5th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `ccaa4455-2d01-4d0a-838c-4904897dbdff`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001176.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- C
- a
- r
- r
- i
- a
- g
- e
-  
- h
- o
- u
- s
- e
- /
- g
- a
- r
- a
- g
- e
-  
- w
- e
- s
- t
-  
- o
- m
- i
- t
- t
- e
- d
-  
- (
- s
- e
- p
- a
- r
- a
- t
- e
- )
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001176 Helm-Hout House - manual model review**

Status: publishable
GERS: ccaa4455-2d01-4d0a-838c-4904897dbdff
Script: pipeline/manual/85001176.py
Packet: models/oregon/by-gers/ccaa4455-2d01-4d0a-838c-4904897dbdff/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 2.5-story Queen Anne Stick shiplap/fishscale, cross gables steep, dormers gingerbread, front/rear porches turned columns, bay east, 1/1 windows, 2 chimneys.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Carriage house/garage west omitted (separate).
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
