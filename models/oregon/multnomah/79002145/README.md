---
nrhp_ref: '79002145'
nrhp_refs_all:
- '79002145'
name: Fenton, William D., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 626 SE 16th Ave
gers_id: 55a81e92-c1c9-4bd6-ad23-0f5c749658a9
status: finished
publishable: true
held_reason: null
lon: -122.64925425999999
lat: 45.518152580000006
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002145.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002145.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002145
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
source_script: pipeline/manual/79002145.py
model_file: models/oregon/multnomah/models-by-gers/55a81e92-c1c9-4bd6-ad23-0f5c749658a9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64925425999999
  lat: 45.518152580000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003530a8258ca95ec0ffc4122054c2464022e758398fa95ec07c421b2554c24640e025dd3b8fa95ec0ada415df50c24640f46e2c288ca95ec030270dda50c246403530a8258ca95ec0ffc4122054c24640
  bbox:
  - -122.6493673
  - 45.5180924
  - -122.6491789
  - 45.5181929
  index_anchor_offset_m: 1.83
---

# 79002145 — Fenton, William D., House

626 SE 16th Ave, Portland, Multnomah County, Oregon.

Status **finished**. GERS `55a81e92-c1c9-4bd6-ad23-0f5c749658a9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002145.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- P
- i
- e
- r
- c
- e
- d
-  
- o
- r
- n
- a
- m
- e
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
- t
- o
-  
- p
- o
- r
- c
- h
-  
- s
- l
- a
- b
- s
- /
- p
- o
- s
- t
- s
- ;
-  
- r
- i
- d
- g
- e
-  
- c
- r
- e
- s
- t
- i
- n
- g
-  
- m
- i
- s
- s
- i
- n
- g
-  
- a
- t
-  
- n
- o
- m
- i
- n
- a
- t
- i
- o
- n
- ,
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

**79002145 Fenton, William D., House - manual model review**

Status: publishable
GERS: 55a81e92-c1c9-4bd6-ad23-0f5c749658a9
Script: pipeline/manual/79002145.py
Packet: models/oregon/by-gers/55a81e92-c1c9-4bd6-ad23-0f5c749658a9/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: Queen Anne variegated shingles, wrap veranda pierced frieze/railing, salient gables vergeboards, porch pediment pargetry, chimney south.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Pierced ornament simplified to porch slabs/posts; ridge cresting missing at nomination, omitted.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
