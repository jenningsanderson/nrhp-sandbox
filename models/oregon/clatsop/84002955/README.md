---
nrhp_ref: '84002955'
nrhp_refs_all:
- '84002955'
name: Ferguson, Albert W., House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1661 Grand Ave.
gers_id: fe4b98ec-135f-403b-85ff-ae3c85088fd5
status: finished
publishable: true
held_reason: null
lon: -123.82465753846154
lat: 46.185896892307696
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002955.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002955.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002955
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
source_script: pipeline/manual/84002955.py
model_file: models/oregon/clatsop/models-by-gers/fe4b98ec-135f-403b-85ff-ae3c85088fd5.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82465753846154
  lat: 46.185896892307696
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000006aba432fc8f45ec087a2409fc81747406b64575ac6f45ec04c14c6bbc81747407da13660c6f45ec09ff87b73c91747404718ab72c6f45ec07579ce71c917474006572f75c6f45ec0341477bcc91747407d1700f4c5f45ec06fd003c4c917474083610a20c6f45ec0a8604326cf174740766b990cc7f45ec031e82917cf17474029893611c7f45ec0195ea4abcf17474052eba28dc8f45ec0d1692794cf174740701b576dc8f45ec056e4219dcb174740466e9747c8f45ec01523a69fcb1747406aba432fc8f45ec087a2409fc8174740
  bbox:
  - -123.8247408
  - 46.18581
  - -123.8245821
  - 46.1860251
  index_anchor_offset_m: 6.38
---

# 84002955 — Ferguson, Albert W., House

1661 Grand Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `fe4b98ec-135f-403b-85ff-ae3c85088fd5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002955.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- F
- l
- a
- t
-  
- 1
- 2
- f
- t
-  
- s
- q
- u
- a
- r
- e
-  
- c
- e
- n
- t
- r
- e
-  
- r
- o
- o
- f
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
- b
- y
-  
- g
- a
- b
- l
- e
- /
- h
- i
- p
-  
- m
- a
- s
- s
- i
- n
- g
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002955 Ferguson, Albert W., House - manual model review**

Status: publishable
GERS: fe4b98ec-135f-403b-85ff-ae3c85088fd5
Script: pipeline/manual/84002955.py
Packet: models/oregon/by-gers/fe4b98ec-135f-403b-85ff-ae3c85088fd5/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text+photos

### Evidence read/viewed
Text+photos: 2.5-story channel siding, stone foundation, north 2-story polygonal bay + gable, Eastlake porch, 4 gables flat centre roof, south hipped kitchen wing, brick chimneys.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Flat 12ft square centre roof approximated by gable/hip massing.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
