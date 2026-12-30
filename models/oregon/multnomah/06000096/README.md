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
lon: -122.64838266470588
lat: 45.60050622352941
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
anchor:
  lon: -122.64838266470588
  lat: 45.60050622352941
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000b3ad0be47ea95ec04d26b8a2decc4640954f45e07ea95ec06a954f45e0cc4640dc4026be7fa95ec06a954f45e0cc4640fa9eecc17fa95ec04d26b8a2decc4640899b53c980a95ec023a70aa1decc46407d7a6ccb80a95ec03c65daa3dccc46403b46c37380a95ec08f6335a7dccc4640dc26817280a95ec02b5c4535dbcc4640bf58294e7fa95ec07e5aa038dbcc46405418004f7fa95ec036c24769dbcc4640540493767ea95ec036c24769dbcc464048e3ab787ea95ec00dcdd0d3dbcc46408aef7a1f7da95ec0b9ce75d0dbcc46409610621d7da95ec0718c09d6ddcc4640250dc9247ea95ec01789bfdcddcc4640426b8f287ea95ec0b866e1a1decc4640b3ad0be47ea95ec04d26b8a2decc4640
  bbox:
  - -122.648486
  - 45.6004397
  - -122.6482614
  - 45.6005942
  index_anchor_offset_m: 0.85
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
