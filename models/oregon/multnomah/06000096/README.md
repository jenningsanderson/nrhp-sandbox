---
nrhp_ref: 06000096
nrhp_refs_all:
- 06000096
name: Fisher, Raymond and Catherine, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1625 NE Marine Dr.
gers_id: a16c8dd8-b95c-4261-945c-a9a58b64b698
status: finished
publishable: true
held_reason: null
lon: -122.6483737
lat: 45.6005019
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000096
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
source_script: pipeline/manual/06000096.py
model_file: models/oregon/multnomah/models-by-gers/a16c8dd8-b95c-4261-945c-a9a58b64b698.gltf
index: models/oregon/multnomah/index.yaml
---

# 06000096 — Fisher, Raymond and Catherine, House

1625 NE Marine Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a16c8dd8-b95c-4261-945c-a9a58b64b698`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000096.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- G
- a
- r
- a
- g
- e
- /
- s
- l
- e
- e
- p
- i
- n
- g
-  
- p
- o
- r
- c
- h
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
- ;
-  
- h
- a
- l
- f
- -
- t
- i
- m
- b
- e
- r
-  
- p
- a
- t
- t
- e
- r
- n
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
-  
- a
- s
-  
- t
- e
- x
- t
- u
- r
- e
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06000096 Fisher, Raymond and Catherine, House - manual model review**

Status: publishable
GERS: a16c8dd8-b95c-4261-945c-a9a58b64b698
Script: pipeline/manual/06000096.py
Packet: models/oregon/by-gers/a16c8dd8-b95c-4261-945c-a9a58b64b698/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 1.5-story Tudor, brick first / stucco half-timber above, slate hip projecting gables all sides, paired 6/6 lead-came, round-arch door, daylight basement north, NW garage.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Garage/sleeping porch simplified; half-timber pattern not modelled as texture.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
