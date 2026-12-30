---
nrhp_ref: '94001069'
nrhp_refs_all:
- '94001069'
name: Wiley, Clark & Greening Bank
state: montana
county: Rosebud
county_slug: rosebud
city: Ingomar
address: Main St.
gers_id: 56b80823-d467-43b8-b581-78cde6bc14eb
status: finished
publishable: true
held_reason: null
lon: -107.37400827142856
lat: 46.57752512857143
eave_height_m: 4.6
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001069
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/94001069.py
model_file: models/montana/rosebud/models-by-gers/56b80823-d467-43b8-b581-78cde6bc14eb.gltf
index: models/montana/rosebud/index.yaml
anchor:
  lon: -107.37400827142856
  lat: 46.57752512857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: conflation/rosebud-chouteau-churn/phase1b.json
  footprint_wkb_hex: 01030000000100000007000000ecbbc73eedd75ac0f9e2e6afeb4947407571c053edd75ac0aac99de3ed494740e91c4d3ff2d75ac09e35898bed49474007640a31f2d75ac05875560bec4947404fbae303f1d75ac0e02a4f20ec494740a8bd2dfdf0d75ac07604cb6ceb494740ecbbc73eedd75ac0f9e2e6afeb494740
  bbox:
  - -107.3741606
  - 46.5774971
  - -107.3738553
  - 46.5775723
  index_anchor_offset_m: 1.66
---

# 94001069 — Wiley, Clark & Greening Bank

Main St., Ingomar, Rosebud County, Montana.

Status **finished**. GERS `56b80823-d467-43b8-b581-78cde6bc14eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94001069.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- tall-ceilinged one-story rectangular brick structure with a partial basement
- southern portion of the building, measuring 25' x 30' in size, was completed in 1914, and an addition to the north prior to 1920 increased the structure's total size to 50' x 30'
- flat roof of the structure is concealed behind a parapet that subtly flares outward at the top with six courses of corbeled brick
- primary surface is of cream-colored brick
- cornice, string course, and a wainscot extending up to window sill height are of darker tan/clay brick
- south elevation incorporates three symmetrical windows and transoms

## Gaps

- FOOTPRINT MISMATCH (major): matched OSM polygon 23.4x~7.5m long east-west cannot be the 15.2x9.1m bank alone; appears to merge adjacent row/Bookman store. Modeled true-dimension bank anchored at footprint SE (entry) corner extending north beyond polygon; exact position inferred.
- Parapet height inferred from tall-ceiling description/photo ratio; no Overture height.
- Hanging sign lettering not modeled (panel only); porch board-and-batten simplified to posts/shed roof/deck.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
