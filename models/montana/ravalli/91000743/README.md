---
nrhp_ref: '91000743'
nrhp_refs_all:
- '91000743'
name: Gavin House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 219 College St.
gers_id: 719caf1e-8152-4ee0-85ad-91db2b95459d
status: finished
publishable: true
held_reason: null
lon: -114.09115736666666
lat: 46.50992415333334
eave_height_m: 4.09
total_height_m: 7.24
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000743
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: 'Minor/moderate: footprint (16.2x13.8m local) includes main block, west 2-story
    porch, NE garage and north strip; north strip interpreted as shed porch/addition per text. Chamfered
    SE corner is cut-away interpretation. Garage protrudes east of main east face per footprint, more
    than photo perspective suggests.'
  gaps_count: 4
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/91000743.py
model_file: models/montana/ravalli/models-by-gers/719caf1e-8152-4ee0-85ad-91db2b95459d.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.09115736666666
  lat: 46.50992415333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000f000000399270c6d5855cc04718ab7246414740aa8c3512d7855cc04da7d0d4464147408685a460d7855cc0a1212ddf444147401b8d32d1d6855cc0fbf664b4444147404b56eafed6855cc03d484f9143414740ec3ce070d5855cc043c3071b4341474022af624cd5855cc0788e12054441474057f3d203d5855cc0efd819f04341474004c765dcd4855cc05a5bc2eb44414740f25b74b2d4855cc0a1212ddf444147403a22dfa5d4855cc006b98b304541474028e89bd9d3855cc02ad725f444414740520b2593d3855cc088354bb846414740ce2335a3d5855cc0ac67525447414740399270c6d5855cc04718ab7246414740
  bbox:
  - -114.0912706
  - 46.5098604
  - -114.0910385
  - 46.5099893
  index_anchor_offset_m: 2.12
---

# 91000743 — Gavin House

219 College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `719caf1e-8152-4ee0-85ad-91db2b95459d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000743.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- flat-roofed, two-story, square, frame residence
- banded, multi-light casement windows with horizonal sash set at "cut-away" corners
- off-center primary entrance on the east elevation
- flat awning over the door, supported by a single iron pipe, features exposed rafter ends
- hexagonal, multi-light lunette is set above the entrance on the second story
- Rounded concrete steps lead to the entrance

## Footprint mismatch

Minor/moderate: footprint (16.2x13.8m local) includes main block, west 2-story porch, NE garage and north strip; north strip interpreted as shed porch/addition per text. Chamfered SE corner is cut-away interpretation. Garage protrudes east of main east face per footprint, more than photo perspective suggests.

## Gaps

- Only one nomination photo (p.1); west/north/south fenestration inferred from text+footprint
- North footprint strip read as shed porch/addition behind garage - interpretation, labelled
- ML height 4.09m rejected for 2 stories; parapet 6.5m estimated
- Stucco colour from B/W photo tone only

## Judge / review summary

_No judge/review summary recorded in index.yaml._
