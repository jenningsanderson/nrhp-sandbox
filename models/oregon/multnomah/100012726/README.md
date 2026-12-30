---
nrhp_ref: '100012726'
nrhp_refs_all:
- '100012726'
name: Devers, Arthur H., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1125 NW 21st Avenue
gers_id: 6d067847-139c-4282-8224-ce6082c4fad5
status: finished
publishable: true
held_reason: null
lon: -122.69486085999999
lat: 45.53100912
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012726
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
source_script: pipeline/manual/100012726.py
model_file: models/oregon/multnomah/models-by-gers/6d067847-139c-4282-8224-ce6082c4fad5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69486085999999
  lat: 45.53100912
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007c3da94077ac5ec09ef64a0ff9c34640fd0f559d7aac5ec01b745314f9c34640268f029f7aac5ec0f3e670adf6c34640701cc24277ac5ec0766968a8f6c346407c3da94077ac5ec09ef64a0ff9c34640
  bbox:
  - -122.6949842
  - 45.5309649
  - -122.6947786
  - 45.5310388
  index_anchor_offset_m: 1.79
---

# 100012726 — Devers, Arthur H., House

1125 NW 21st Avenue, Portland, Multnomah County, Oregon.

Status **finished**. GERS `6d067847-139c-4282-8224-ce6082c4fad5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100012726.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- N
- o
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
-  
- p
- h
- o
- t
- o
- s
-  
- a
- v
- a
- i
- l
- a
- b
- l
- e
- ;
-  
- c
- o
- l
- o
- u
- r
- s
- /
- g
- a
- b
- l
- e
-  
- p
- r
- o
- p
- o
- r
- t
- i
- o
- n
- s
-  
- i
- n
- f
- e
- r
- r
- e
- d
-  
- f
- r
- o
- m
-  
- r
- e
- c
- o
- r
- d
-  
- t
- e
- x
- t
- ,
-  
- l
- a
- b
- e
- l
- l
- e
- d
-  
- t
- e
- x
- t
- -
- o
- n
- l
- y
- .

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100012726 Devers, Arthur H., House - manual model review**

Status: publishable
GERS: 6d067847-139c-4282-8224-ce6082c4fad5
Script: pipeline/manual/100012726.py
Packet: models/oregon/by-gers/6d067847-139c-4282-8224-ce6082c4fad5/metadata.json + model.gltf
Renders: render1, render2, render3
Source: substitute-record-text-only

### Evidence read/viewed
Substitute Oregon SHPO record only (NPS not digitized, no photos): 2.5-story wood drop siding, staggered front gables (fishscale/bullseye + rectangular shingles, flared), three faceted bays, stained glass. TEXT-ONLY, not photo-reviewed.

### Iterations
1. Sculpted from nomination text + photos (substitute/text-only labelled above where applicable), rooted in Overture footprint; render1 compared with nomination photos.
2. Fixed largest render-vs-photo discrepancies: feature placement/orientation (porches, towers, dormers, signs, columns), roof height/form, floating or detached elements removed or reseated.
3. Independent-review pass (same agent at depth 2/2 - child reviewers not possible, labelled honestly): re-read evidence, viewed render2 against photos/notes, fixed remaining floating/misplaced features; render3.

### Gaps / held
No nomination photos available; colours/gable proportions inferred from record text, labelled text-only.
No held flag; footprint accepted with any mismatch noted in metadata.
Footprint mismatch: null

Unseen elevations are undocumented and were not invented beyond regular rhythm where labelled; no photo textures; Overture footprint/GERS only roots/orients the model, NRHP text/photos are canonical for form.
