---
nrhp_ref: '06001034'
nrhp_refs_all:
- '06001034'
name: Grand Central Public Market
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 808 SE Morrison St.
gers_id: 7899eea2-f8df-43ad-bd74-39015075f637
status: finished
publishable: true
held_reason: null
lon: -122.65721311428571
lat: 45.516921471428574
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001034.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001034.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001034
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
source_script: pipeline/manual/06001034.py
model_file: models/oregon/multnomah/models-by-gers/7899eea2-f8df-43ad-bd74-39015075f637.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65721311428571
  lat: 45.516921471428574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000a3433b0213aa5ec0c383c19030c24640ef47403b16aa5ec0f3075e8830c246409b32dc2516aa5ec085ffbe901fc246404fda0a5009aa5ec09c6f9fb01fc2464049d51b5a09aa5ec02163a4cd27c24640a2ef6e6509aa5ec00b783ea830c24640a3433b0213aa5ec0c383c19030c24640
  bbox:
  - -122.6576069
  - 45.5165883
  - -122.6568184
  - 45.5171099
  index_anchor_offset_m: 5.69
---

# 06001034 — Grand Central Public Market

808 SE Morrison St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7899eea2-f8df-43ad-bd74-39015075f637`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06001034.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- T
- o
- w
- e
- r
-  
- p
- o
- s
- i
- t
- i
- o
- n
- s
-  
- a
- t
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
- c
- o
- r
- n
- e
- r
- s
-  
- a
- p
- p
- r
- o
- x
- ;
-  
- c
- o
- r
- r
- u
- g
- a
- t
- e
- d
-  
- s
- h
- e
- a
- t
- h
- i
- n
- g
-  
- e
- r
- a
-  
- n
- o
- t
-  
- m
- o
- d
- e
- l
- l
- e
- d
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06001034 Grand Central Public Market - manual model review**

Status: publishable
GERS: 7899eea2-f8df-43ad-bd74-39015075f637
Script: pipeline/manual/06001034.py
Packet: models/oregon/by-gers/7899eea2-f8df-43ad-bd74-39015075f637/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-scanned-text-page-images+photos

### Evidence read/viewed
Scanned text read + photos: 200x185ft full-block 1-story+mezzanine Spanish Colonial stucco, four corner 2-story towers pyramidal terra-cotta roofs arched triples, ribbon mezzanine windows, marquee all sides, storefronts.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Tower positions at footprint corners approx; corrugated sheathing era not modelled.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
