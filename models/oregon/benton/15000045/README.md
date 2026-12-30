---
nrhp_ref: '15000045'
nrhp_refs_all:
- '15000045'
name: Gorman, Hannah and Eliza, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 641 NW. 4th St.
gers_id: 170b9be5-5823-47fa-ab24-f3bed91b13f7
status: finished
publishable: true
held_reason: null
lon: -123.25886796
lat: 44.570084359999996
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000045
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
source_script: pipeline/manual/15000045.py
model_file: models/oregon/benton/models-by-gers/170b9be5-5823-47fa-ab24-f3bed91b13f7.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.25886796
  lat: 44.570084359999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000af67be3992d05ec0646e089ff74846401b800d8890d05ec028cc20e3f6484640bc9179e48fd05ec0f70d02e1f94846401bd9959691d05ec032b0e99cfa484640af67be3992d05ec0646e089ff7484640
  bbox:
  - -123.2589249
  - 44.5700344
  - -123.2587825
  - 44.5701481
  index_anchor_offset_m: 1.37
---

# 15000045 — Gorman, Hannah and Eliza, House

641 NW. 4th St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `170b9be5-5823-47fa-ab24-f3bed91b13f7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/15000045.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- B
- o
- a
- r
- d
- e
- d
-  
- w
- i
- n
- d
- o
- w
- s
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
- g
- l
- a
- z
- e
- d
- ;
-  
- g
- a
- r
- a
- g
- e
-  
- n
- o
- n
- -
- c
- o
- n
- t
- r
- i
- b
- u
- t
- i
- n
- g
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

**15000045 Gorman, Hannah and Eliza, House - manual model review**

Status: publishable
GERS: 170b9be5-5823-47fa-ab24-f3bed91b13f7
Script: pipeline/manual/15000045.py
Packet: models/oregon/by-gers/170b9be5-5823-47fa-ab24-f3bed91b13f7/metadata.json + model.gltf
Renders: render1, render2, render3
Source: nomination-text-embedded-or-separate-photos

### Evidence read/viewed
Scanned nomination text read as page images + embedded photos: c.1857 one-story wing + c.1866 1.5-story upright Gothic Revival upright-and-wing, weatherboard/shiplap, steep upright gable, brick chimney, west porches.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
Boarded windows modelled glazed; garage non-contributing omitted.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
